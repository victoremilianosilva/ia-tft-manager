from collections.abc import Mapping, Sequence
import copy

from decision_identity import validate_player_identity_envelope

import torch

from action_contract import (
    MASK_SHAPES,
    MASK_SNAPSHOT_HASH_ALGORITHM,
    ACTION_CONTRACT_ID, ACTION_CONTRACT_VERSION, ACTION_CONTRACT_HASH,
    MASK_CONTRACT_ID, MASK_CONTRACT_VERSION, MASK_CONTRACT_HASH,
    hash_mask_row,
)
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
        # Compact per-transition sidecar. Each row owns one decision/result/next
        # record; equal result/next envelopes share one owned object.
        self._metadata_records = [None for _ in range(self.num_steps)]
        # Native transitions retain one lobby-level sidecar with pinned C++
        # owners; no per-player snapshot dictionaries or deepcopy are created.
        self._native_metadata_records = [None for _ in range(self.num_steps)]
        # Temporal facts are scalar/compact sidecar rows, not copied snapshots.
        self._temporal_records = [None for _ in range(self.num_steps)]
        self._temporal_seen_by_agent = {}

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
        # ACTION MASKS
        # ============================================================

        self.masks = {}

        if mask_shapes is not None:

            for name, shape in mask_shapes.items():

                self.masks[name] = torch.zeros(
                    (
                        self.num_steps,
                        self.num_envs,
                        *shape
                    ),
                    dtype=torch.bool,
                    device=self.device
                )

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
        snapshot_metadata=None,
        result_snapshot_metadata=None,
        next_snapshot_metadata=None,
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

            num_agents = num_lobbies * 8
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
            semantic_entity_identity = semantic_state.get("entity_identity")
            if semantic_entity_identity is not None:
                if not isinstance(semantic_entity_identity, Sequence) or len(semantic_entity_identity) != self.num_envs:
                    raise ValueError("semantic entity identity must contain one row per rollout agent")
                if not native_metadata_present:
                    for row_index, identity in enumerate(semantic_entity_identity):
                        if not isinstance(identity, Mapping):
                            raise TypeError(f"semantic entity identity row {row_index} must be a mapping")
                        occupied = identity.get("occupied")
                        unit_uuids = identity.get("unit_uuids")
                        shop_revisions = identity.get("shop_offer_revisions")
                        if (
                            not isinstance(occupied, Sequence) or len(occupied) != self.semantic_entity_slots
                            or any(not isinstance(value, bool) for value in occupied)
                            or not isinstance(unit_uuids, Sequence) or len(unit_uuids) != self.semantic_entity_slots
                            or any(not isinstance(value, str) for value in unit_uuids)
                            or not isinstance(shop_revisions, Sequence) or len(shop_revisions) != 5
                            or any(type(value) is not int or value < 0 for value in shop_revisions)
                        ):
                            raise ValueError(f"semantic entity identity row {row_index} has invalid slot-aligned fields")
                        nonempty_uuids = [value for value in unit_uuids if value]
                        if len(nonempty_uuids) != len(set(nonempty_uuids)):
                            raise ValueError(f"semantic entity identity row {row_index} contains duplicate physical UUIDs")
                        if any(occupied[index] != bool(unit_uuids[index]) for index in range(self.semantic_entity_slots)):
                            raise ValueError(f"semantic entity identity row {row_index} occupancy/UUID mismatch")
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
            if not isinstance(item_state, dict):
                raise ValueError("semantic item/anvil tensors are required for native rollout rows")
            semantic_trait_ids = self._to_tensor(
                item_state.get("trait_ids"), dtype=torch.long
            )
            expected_item_state = semantic_item_state_tensors(
                semantic_numeric, trait_ids=semantic_trait_ids
            )
            if set(item_state) != set(expected_item_state):
                raise ValueError("semantic item/anvil tensor fields do not match the v6 contract")
            for field, expected_value in expected_item_state.items():
                provided_value = item_state.get(field)
                if (
                    not isinstance(provided_value, torch.Tensor)
                    or provided_value.dtype != expected_value.dtype
                    or provided_value.device != expected_value.device
                    or tuple(provided_value.shape) != tuple(expected_value.shape)
                    or not torch.equal(provided_value, expected_value)
                ):
                    raise ValueError(
                        f"semantic item/anvil field {field} is not aligned with the numeric projection"
                    )

        self.semantic_numeric[self.ptr].copy_(semantic_numeric)
        self.semantic_champion_ids[self.ptr].copy_(semantic_champion_ids)
        self.semantic_trait_ids[self.ptr].copy_(semantic_trait_ids)

        metadata_groups = (
            ("snapshot_metadata", snapshot_metadata),
            ("result_snapshot_metadata", result_snapshot_metadata),
            ("next_snapshot_metadata", next_snapshot_metadata),
        )
        supplied_groups = [value is not None for _, value in metadata_groups]
        if native_metadata_present and any(supplied_groups):
            raise ValueError("Native rollout metadata cannot be mixed with expanded snapshot rows.")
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
            if self.num_envs % 8 != 0:
                raise ValueError("Native rollout agents must be grouped in complete eight-player lobbies.")
            lobby_count = self.num_envs // 8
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
                not isinstance(traces, Sequence) or isinstance(traces, (str, bytes)) or len(traces) != 8
                or not isinstance(outcomes, Sequence) or isinstance(outcomes, (str, bytes)) or len(outcomes) != 8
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
                if getattr(next_snapshot, "player_count", None) != 8:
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

            # Validate every lobby/player row, not only lobby zero. A batch can
            # contain independent Engine instances and episode revisions; the
            # native sidecar must preserve each one without Python expansion.
            for lobby_index in range(lobby_count):
                start = lobby_index * 8
                stop = start + 8
                lobby_decisions = decision_identities[start:stop]
                lobby_next = next_identities[start:stop]
                for player_index, (decision_identity, next_identity_row) in enumerate(
                    zip(lobby_decisions, lobby_next)
                ):
                    for label, identity in (
                        ("decision", decision_identity),
                        ("next", next_identity_row),
                    ):
                        if not isinstance(identity, Mapping):
                            raise TypeError(
                                f"Native rollout {label} identity is invalid for "
                                f"lobby={lobby_index}, player={player_index}."
                            )
                        if (
                            identity.get("player_id") != player_index
                            or identity.get("lobby_index") != lobby_index
                            or not isinstance(identity.get("engine_instance_id"), str)
                            or not identity.get("engine_instance_id", "").strip()
                        ):
                            raise ValueError(
                                f"Native rollout {label} identity is misaligned for "
                                f"lobby={lobby_index}, player={player_index}."
                            )
                        for field in ("episode_id", "decision_sequence", "player_decision_sequence"):
                            value = identity.get(field)
                            if isinstance(value, bool) or not isinstance(value, int) or value < 0:
                                raise ValueError(
                                    f"Native rollout {label} identity has invalid {field} "
                                    f"for lobby={lobby_index}, player={player_index}."
                                )
                    decision_digest = decision_hashes[start + player_index]
                    next_digest = next_hashes[start + player_index]
                    for label, digest in (("decision", decision_digest), ("next", next_digest)):
                        if (
                            not isinstance(digest, str)
                            or len(digest) != 64
                            or any(character not in "0123456789abcdef" for character in digest)
                        ):
                            raise ValueError(
                                f"Native rollout {label} hash is invalid for "
                                f"lobby={lobby_index}, player={player_index}."
                            )
                    if not isinstance(decision_entity_identity[start + player_index], Mapping):
                        raise TypeError(
                            f"Native rollout decision entity identity is invalid for "
                            f"lobby={lobby_index}, player={player_index}."
                        )
                    if not isinstance(next_entity_identity[start + player_index], Mapping):
                        raise TypeError(
                            f"Native rollout next entity identity is invalid for "
                            f"lobby={lobby_index}, player={player_index}."
                        )

                lobby_context = action_contexts[lobby_index]
                if (
                    not isinstance(lobby_context, Mapping)
                    or lobby_context.get("contract_id") != "tft.engine.action-context"
                    or lobby_context.get("contract_version") != 1
                ):
                    raise ValueError(
                        f"Native rollout action context has an unsupported contract "
                        f"for lobby={lobby_index}."
                    )
                lobby_traces = lobby_context.get(
                    "action_traces", lobby_context.get("action_trace")
                )
                lobby_outcomes = lobby_context.get("action_outcome_events")
                lobby_temporal = lobby_context.get("temporal_events")
                if (
                    not isinstance(lobby_traces, Sequence)
                    or isinstance(lobby_traces, (str, bytes))
                    or len(lobby_traces) != 8
                    or not isinstance(lobby_outcomes, Sequence)
                    or isinstance(lobby_outcomes, (str, bytes))
                    or len(lobby_outcomes) != 8
                    or not isinstance(lobby_temporal, Sequence)
                    or isinstance(lobby_temporal, (str, bytes))
                ):
                    raise ValueError(
                        f"Native rollout action context is incomplete for lobby={lobby_index}."
                    )

                lobby_next_snapshot = next_snapshots[lobby_index]
                if isinstance(lobby_next_snapshot, Mapping):
                    if lobby_next_snapshot.get("native_state_snapshot") is None:
                        raise ValueError(
                            f"Native rollout next snapshot has no pinned native owner "
                            f"for lobby={lobby_index}."
                        )
                    context_engine_id = lobby_next_snapshot.get("engine_instance_id")
                    context_episode_id = lobby_next_snapshot.get("episode_id")
                    context_sequence = lobby_next_snapshot.get("decision_sequence")
                else:
                    context_engine_id = getattr(lobby_next_snapshot, "engine_instance_id", None)
                    context_episode_id = getattr(lobby_next_snapshot, "episode_id", None)
                    context_sequence = getattr(lobby_next_snapshot, "snapshot_sequence", None)
                    if getattr(lobby_next_snapshot, "player_count", None) != 8:
                        raise ValueError(
                            f"Native rollout next context must describe eight players "
                            f"for lobby={lobby_index}."
                        )
                representative_identity = lobby_next[0]
                if (
                    context_engine_id != representative_identity.get("engine_instance_id")
                    or context_episode_id != representative_identity.get("episode_id")
                    or (
                        context_sequence is not None
                        and context_sequence != representative_identity.get("decision_sequence")
                    )
                ):
                    raise ValueError(
                        f"Native rollout next context does not match its PPO identity "
                        f"for lobby={lobby_index}."
                    )
        if any(supplied_groups) and not all(supplied_groups):
            raise ValueError(
                "Identidade da decisão, resultado e próxima observação devem ser "
                "armazenadas juntas."
            )

        if self.ptr > 0:
            previous_native = self._native_metadata_records[0] is not None
            previous_expanded = self._metadata_records[0] is not None
            current_native = native_metadata_present
            current_expanded = all(supplied_groups)
            if previous_native != current_native or previous_expanded != current_expanded:
                raise ValueError(
                    "O rollout não pode misturar modos de identidade nativa e expandida."
                )

        normalized_groups = {}
        # Always initialize the transactional causal update set: add() also
        # accepts transitions without identity metadata (e.g. PPO-only buffers).
        temporal_seen_updates = {}
        if all(supplied_groups):
            for group_name, group in metadata_groups:
                if len(group) != self.num_envs:
                    raise ValueError(
                        f"{group_name} deve conter uma identidade por agente: "
                        f"{len(group)} != {self.num_envs}"
                    )
                normalized = []
                for index, metadata in enumerate(group):
                    if not isinstance(metadata, dict):
                        raise TypeError(f"{group_name}[{index}] deve ser um dicionário.")
                    required = (
                        "engine_instance_id", "episode_id",
                        "decision_sequence", "player_decision_sequence", "player_id", "lobby_index",
                    )
                    missing = [key for key in required if key not in metadata]
                    if missing:
                        raise ValueError(
                            f"{group_name}[{index}] sem campos obrigatórios: {missing}"
                        )
                    engine_instance_id = metadata["engine_instance_id"]
                    if not isinstance(engine_instance_id, str) or not engine_instance_id.strip():
                        raise ValueError(
                            f"{group_name}[{index}].engine_instance_id deve ser texto não vazio."
                        )
                    for identity_field in ("episode_id", "decision_sequence", "player_id", "lobby_index"):
                        identity_value = metadata[identity_field]
                        if (
                            isinstance(identity_value, bool)
                            or not isinstance(identity_value, int)
                            or identity_value < 0
                        ):
                            raise ValueError(
                                f"{group_name}[{index}].{identity_field} deve ser inteiro não negativo."
                            )
                    envelope = metadata.get("identity")
                    if envelope is not None:
                        try:
                            validate_player_identity_envelope(
                                envelope,
                                engine_instance_id=engine_instance_id,
                                episode_id=metadata["episode_id"],
                                snapshot_sequence=metadata["decision_sequence"],
                                player_decision_sequence=metadata["player_decision_sequence"],
                                player_id=metadata["player_id"],
                                round_number=metadata.get("round", 0),
                            )
                        except (TypeError, ValueError) as exc:
                            raise ValueError(
                                f"{group_name}[{index}].identity inválida: {exc}"
                            ) from exc
                    normalized.append(metadata)
                normalized_groups[group_name] = normalized
    
            identity_presence = [
                metadata.get("identity") is not None
                for group in normalized_groups.values()
                for metadata in group
            ]
            if any(identity_presence) and not all(identity_presence):
                raise ValueError(
                    "O rollout não pode misturar linhas com e sem envelope canônico de identidade."
                )
    
            for index, (decision, result, next_state) in enumerate(zip(
                normalized_groups["snapshot_metadata"],
                normalized_groups["result_snapshot_metadata"],
                normalized_groups["next_snapshot_metadata"],
            )):
                if decision["player_id"] != result["player_id"] or decision["player_id"] != next_state["player_id"]:
                    raise ValueError(f"Identidade de player divergente na transição {index}.")
                if decision["lobby_index"] != result["lobby_index"] or decision["lobby_index"] != next_state["lobby_index"]:
                    raise ValueError(f"Identidade de lobby divergente na transição {index}.")
                if decision["engine_instance_id"] != result["engine_instance_id"] or decision["engine_instance_id"] != next_state["engine_instance_id"]:
                    raise ValueError(f"Engine divergente na transição {index}.")
                if decision["episode_id"] != result["episode_id"]:
                    raise ValueError(f"Episode divergente entre decisão e resultado na transição {index}.")
                if result["player_decision_sequence"] <= decision["player_decision_sequence"]:
                    raise ValueError(f"Sequência individual do resultado não avança na transição {index}.")
                action_trace = result.get("action_trace")
                if action_trace is None:
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_trace é obrigatório para transições identificadas."
                    )
                if not isinstance(action_trace, dict):
                    raise TypeError(
                        f"result_snapshot_metadata[{index}].action_trace deve ser um dicionário."
                    )
                trace_player_id = action_trace.get("player_id")
                if (
                    isinstance(trace_player_id, bool)
                    or not isinstance(trace_player_id, int)
                    or trace_player_id != decision["player_id"]
                ):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_trace.player_id "
                        "não corresponde ao jogador da transição."
                    )
                for action_field in ("requested_action", "effective_action"):
                    action_values = action_trace.get(action_field)
                    if not isinstance(action_values, (list, tuple)) or len(action_values) != actions.shape[1]:
                        raise ValueError(
                            f"result_snapshot_metadata[{index}].action_trace.{action_field} "
                            f"deve conter {actions.shape[1]} parâmetros."
                        )
                    try:
                        normalized_values = [int(value) for value in action_values]
                    except (TypeError, ValueError, OverflowError) as exc:
                        raise ValueError(
                            f"result_snapshot_metadata[{index}].action_trace.{action_field} "
                            "deve conter inteiros."
                        ) from exc
                    if any(isinstance(value, bool) or int(value) != value for value in action_values):
                        raise ValueError(
                            f"result_snapshot_metadata[{index}].action_trace.{action_field} "
                            "deve conter inteiros sem coerção."
                        )
                    if action_field == "requested_action":
                        stored_action = actions[index].detach().cpu().tolist()
                        if normalized_values != stored_action:
                            raise ValueError(
                                f"Ação PPO diverge da ação solicitada à Engine na transição {index}: "
                                f"{stored_action} != {normalized_values}."
                            )
                if not isinstance(action_trace.get("handler_applied"), bool):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_trace.handler_applied deve ser booleano."
                    )
                status_reason = action_trace.get("status_reason")
                if not isinstance(status_reason, str) or not status_reason.strip():
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_trace.status_reason deve ser texto não vazio."
                    )
                action_event = result.get("action_outcome_event")
                if not isinstance(action_event, dict):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_outcome_event é obrigatório e deve ser um dicionário."
                    )
                if (
                    action_event.get("contract_id") != "tft.engine.action-outcome-event"
                    or action_event.get("contract_version") != 1
                    or action_event.get("engine_instance_id") != decision["engine_instance_id"]
                    or action_event.get("episode_id") != decision["episode_id"]
                    or action_event.get("player_id") != decision["player_id"]
                    or action_event.get("source_player_decision_sequence") != decision["player_decision_sequence"]
                    or action_event.get("outcome_player_decision_sequence") != result["player_decision_sequence"]
                    or not isinstance(action_event.get("event_id"), str)
                    or not action_event.get("event_id", "").strip()
                    or not isinstance(action_event.get("mask_permitted"), bool)
                    or action_event.get("preflight_accepted") is not True
                    or action_event.get("decision_advanced") is not True
                    or not isinstance(action_event.get("execution_status"), str)
                    or not action_event.get("execution_status", "").strip()
                    or not isinstance(action_event.get("handler_applied"), bool)
                    or not isinstance(action_event.get("status_reason"), str)
                    or not action_event.get("status_reason", "").strip()
                ):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_outcome_event possui contrato/identidade inválidos."
                    )
                affected_entities = action_event.get("affected_unit_uuids")
                if not isinstance(affected_entities, (list, tuple)):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_outcome_event possui referências inválidas."
                    )
                expected_execution_status = (
                    "applied" if action_event["handler_applied"] else
                    ("not_processed" if action_event["status_reason"] == "player_eliminated" else
                     ("partial" if len(affected_entities) else "no_effect"))
                )
                if action_event["execution_status"] != expected_execution_status:
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_outcome_event possui status de execução inconsistente."
                    )
                event_requested = action_event.get("requested_action")
                event_normalized = action_event.get("normalized_action")
                event_effective = action_event.get("effective_action")
                if (
                    event_requested != action_trace.get("requested_action")
                    or event_normalized != event_requested
                    or event_effective != action_trace.get("effective_action")
                ):
                    raise ValueError(
                        f"result_snapshot_metadata[{index}].action_outcome_event diverge do trace de execução."
                    )

                temporal_contract_id = result.get("temporal_contract_id")
                if temporal_contract_id is not None:
                    if temporal_contract_id != "tft.engine.temporal-history" or result.get("temporal_contract_version") != 1:
                        raise ValueError(f"Contrato temporal incompatível na transição {index}.")
                    temporal_events = result.get("temporal_events")
                    if not isinstance(temporal_events, (list, tuple)):
                        raise ValueError(f"TemporalEvents ausentes na transição {index}.")
                    previous_global_sequence = 0
                    temporal_ids = set()
                    action_temporal_ids = set()
                    temporal_agent_key = (decision["engine_instance_id"], decision["player_id"])
                    prior_episode, prior_ids = temporal_seen_updates.get(
                        temporal_agent_key,
                        self._temporal_seen_by_agent.get(temporal_agent_key, (decision["episode_id"], ())),
                    )
                    prior_temporal_ids = (
                        tuple(prior_ids) if prior_episode == decision["episode_id"] else ()
                    )
                    known_temporal_ids = set(prior_temporal_ids)
                    decision_anchors = decision.get("temporal_causal_anchor_ids", ())
                    result_anchors = result.get("temporal_causal_anchor_ids", ())
                    if (
                        not isinstance(decision_anchors, (list, tuple))
                        or not isinstance(result_anchors, (list, tuple))
                        or any(not isinstance(anchor, str) or not anchor.strip()
                               for anchor in (*decision_anchors, *result_anchors))
                    ):
                        raise ValueError(f"Causal anchors inválidos na transição {index}.")
                    # Decision anchors belong to the history observed before this
                    # action. Result anchors may point at facts emitted by this very
                    # transition, so they must not be classified as prior duplicates.
                    known_temporal_ids.update(decision_anchors)
                    for event_index, event in enumerate(temporal_events):
                        if not isinstance(event, dict):
                            raise TypeError(f"temporal_events[{event_index}] deve ser um dicionário.")
                        sequence = event.get("global_sequence")
                        if (
                            event.get("contract_id") != "tft.engine.temporal-event"
                            or event.get("contract_version") != 1
                            or event.get("engine_instance_id") != decision["engine_instance_id"]
                            or event.get("episode_id") != decision["episode_id"]
                            or not isinstance(event.get("event_id"), str) or not event["event_id"].strip()
                            or not isinstance(event.get("event_type"), str) or not event["event_type"].strip()
                            or isinstance(sequence, bool) or not isinstance(sequence, int)
                            or sequence <= previous_global_sequence
                            or event.get("scope") not in ("player", "lobby")
                            or not isinstance(event.get("delayed"), bool)
                        ):
                            raise ValueError(f"TemporalEvent inválido/fora de ordem na transição {index}, evento {event_index}.")
                        if event["event_id"] in temporal_ids or event["event_id"] in known_temporal_ids:
                            raise ValueError(f"TemporalEvent duplicado na transição/episódio {index}.")
                        causal_event_id = event.get("causal_event_id", "")
                        if causal_event_id and causal_event_id not in known_temporal_ids and causal_event_id not in temporal_ids:
                            raise ValueError(f"TemporalEvent sem evento causal previamente observado na transição {index}.")
                        temporal_ids.add(event["event_id"])
                        previous_global_sequence = sequence
                        if event.get("event_type") == "action_outcome":
                            action_temporal_ids.add(event["event_id"])
                        event_player = event.get("player_id")
                        if event.get("scope") == "player" and event_player != decision["player_id"]:
                            raise ValueError(f"TemporalEvent cruzou jogadores na transição {index}.")
                        if event.get("scope") == "lobby" and event_player != -1:
                            raise ValueError(f"TemporalEvent de lobby possui owner inválido na transição {index}.")
                        if event.get("delayed") and event.get("causal_event_id"):
                            source_sequence = event.get("source_player_decision_sequence")
                            observed_sequence = event.get("observed_player_decision_sequence")
                            if (
                                isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
                                or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
                                or source_sequence >= observed_sequence
                            ):
                                raise ValueError(f"Referência causal temporal inválida na transição {index}.")
                    if action_event["event_id"] not in action_temporal_ids:
                        raise ValueError(f"ActionOutcomeEvent sem referência no histórico temporal da transição {index}.")
                    if any(anchor not in known_temporal_ids and anchor not in temporal_ids
                           for anchor in result_anchors):
                        raise ValueError(f"Causal anchor do resultado sem evento observado na transição {index}.")
                    ordered_temporal_ids = list(prior_temporal_ids)
                    for anchor in (*decision_anchors, *result_anchors):
                        if anchor not in ordered_temporal_ids:
                            ordered_temporal_ids.append(anchor)
                    for event in temporal_events:
                        if event["event_id"] not in ordered_temporal_ids:
                            ordered_temporal_ids.append(event["event_id"])
                    # The producer retains at most 256 facts. Mirror that bound
                    # in the cross-step validator instead of growing per episode.
                    temporal_seen_updates[temporal_agent_key] = (
                        decision["episode_id"], tuple(ordered_temporal_ids[-256:])
                    )
                if result["decision_sequence"] <= decision["decision_sequence"]:
                    raise ValueError(f"Sequência do resultado não avança na transição {index}.")
                if next_state["episode_id"] == result["episode_id"]:
                    if next_state["decision_sequence"] != result["decision_sequence"]:
                        raise ValueError(f"Próximo snapshot não corresponde ao resultado na transição {index}.")
                    if next_state["player_decision_sequence"] != result["player_decision_sequence"]:
                        raise ValueError(f"Próxima sequência individual não corresponde ao resultado na transição {index}.")
                elif (
                    next_state["episode_id"] <= result["episode_id"]
                    or next_state["decision_sequence"] <= result["decision_sequence"]
                    or next_state["player_decision_sequence"] <= result["player_decision_sequence"]
                ):
                    raise ValueError(f"Auto-reset não avança identidade na transição {index}.")
    
                mask_hash = decision.get("mask_snapshot_hash")
                if not isinstance(mask_hash, str) or len(mask_hash) != 64 or any(
                    char not in "0123456789abcdef" for char in mask_hash
                ):
                    raise ValueError(
                        f"snapshot_metadata[{index}].mask_snapshot_hash deve ser SHA-256 hexadecimal."
                    )
                if decision.get("mask_snapshot_hash_algorithm") != MASK_SNAPSHOT_HASH_ALGORITHM:
                    raise ValueError(
                        f"snapshot_metadata[{index}] usa algoritmo de hash de mask desconhecido."
                    )
    
                # Production collection supplies the complete bundle. Recompute
                # its digest at the storage boundary instead of trusting a
                # well-formed SHA-256 string detached from the actual tensors.
                if self.masks:
                    expected_contract = {
                        "action_contract_id": ACTION_CONTRACT_ID,
                        "action_contract_version": ACTION_CONTRACT_VERSION,
                        "action_contract_hash": ACTION_CONTRACT_HASH,
                        "mask_contract_id": MASK_CONTRACT_ID,
                        "mask_contract_version": MASK_CONTRACT_VERSION,
                        "mask_contract_hash": MASK_CONTRACT_HASH,
                    }
                    for field, expected_value in expected_contract.items():
                        if decision.get(field) != expected_value:
                            raise ValueError(
                                f"snapshot_metadata[{index}].{field} ausente ou incompatível."
                            )
                    if set(masks_dict) != set(MASK_SHAPES):
                        raise ValueError(
                            "Rollout exige exatamente as 12 action masks do contrato v1."
                        )
                    for mask_name, mask_shape in MASK_SHAPES.items():
                        mask_tensor = masks_dict[mask_name]
                        if not isinstance(mask_tensor, torch.Tensor):
                            raise TypeError(f"Máscara '{mask_name}' deve ser torch.Tensor.")
                        if mask_tensor.dtype != torch.bool:
                            raise TypeError(f"Máscara '{mask_name}' deve usar torch.bool.")
                        if tuple(mask_tensor.shape) != (self.num_envs, *mask_shape):
                            raise ValueError(
                                f"Shape inválido para máscara '{mask_name}' no rollout: "
                                f"{tuple(mask_tensor.shape)}."
                            )
                    actual_mask_hash = hash_mask_row({
                        name: masks_dict[name][index]
                        for name in MASK_SHAPES
                    })
                    if actual_mask_hash != mask_hash:
                        raise ValueError(
                            f"Hash da máscara não corresponde ao conteúdo armazenado "
                            f"na transição {index}."
                        )
    
            for group_name, group in normalized_groups.items():
                by_lobby = {}
                for metadata in group:
                    key = metadata["lobby_index"]
                    identity = (
                        metadata["engine_instance_id"],
                        metadata["episode_id"],
                        metadata["decision_sequence"],
                    )
                    previous = by_lobby.setdefault(key, identity)
                    if previous != identity:
                        raise ValueError(
                            f"Snapshot inconsistente em {group_name} dentro da lobby {key}."
                        )
    
        # Semantic projection is part of the same decision record, not an
        # independently shuffled feature batch. Bind every row to its native
        # snapshot hash and full decision identity before storing it.
        if all(supplied_groups):
            decision_metadata = normalized_groups["snapshot_metadata"]
            if any("semantic_projection_hash" in row for row in decision_metadata):
                if semantic_state is None:
                    raise ValueError("Transição identificada exige semantic_state nativo.")
                semantic_identities = semantic_state.get("identities")
                semantic_hashes = semantic_state.get("hashes")
                semantic_entity_identity = semantic_state.get("entity_identity")
                if (
                    not isinstance(semantic_entity_identity, Sequence)
                    or len(semantic_entity_identity) != self.num_envs
                ):
                    raise ValueError("Semantic state does not contain physical entity identity per transition.")
                contract_hash = semantic_state.get("contract_hash")
                if (
                    semantic_state.get("contract_id") != "tft.ppo.semantic-native-state.v8"
                    or not isinstance(contract_hash, str)
                    or len(contract_hash) != 64
                    or any(char not in "0123456789abcdef" for char in contract_hash)
                ):
                    raise ValueError("Semantic state is missing its versioned projection contract identity.")
                if (
                    not isinstance(semantic_identities, Sequence)
                    or len(semantic_identities) != self.num_envs
                    or not isinstance(semantic_hashes, Sequence)
                    or len(semantic_hashes) != self.num_envs
                ):
                    raise ValueError("Semantic state não contém identidade/hash por transição.")
                identity_fields = (
                    "engine_instance_id", "episode_id", "decision_sequence",
                    "player_decision_sequence", "player_id", "round", "lobby_index",
                )
                for index, metadata in enumerate(decision_metadata):
                    expected_identity = {field: metadata.get(field) for field in identity_fields}
                    if (
                        not isinstance(semantic_identities[index], dict)
                        or dict(semantic_identities[index]) != expected_identity
                        or metadata.get("semantic_identity") != expected_identity
                    ):
                        raise ValueError(
                            f"Semantic identity diverge do snapshot na transição {index}."
                        )
                    if metadata.get("semantic_entity_identity") != semantic_entity_identity[index]:
                        raise ValueError(
                            f"Physical entity identity diverges from the snapshot at transition {index}."
                        )
                    digest = semantic_hashes[index]
                    if (
                        not isinstance(digest, str)
                        or len(digest) != 64
                        or any(char not in "0123456789abcdef" for char in digest)
                        or digest != metadata.get("semantic_projection_hash")
                        or metadata.get("semantic_projection_contract_id") != semantic_state.get("contract_id")
                        or metadata.get("semantic_projection_contract_hash") != semantic_state.get("contract_hash")
                    ):
                        raise ValueError(
                            f"Semantic projection hash/contract diverge do snapshot na transição {index}."
                        )

        temporal_records = None
        if all(supplied_groups):
            temporal_records = []
            for row in normalized_groups["result_snapshot_metadata"]:
                # Move the incremental temporal stream to its own compact sidecar.
                # It is copied once, never once per decision/result/next envelope.
                events = row.pop("temporal_events", [])
                temporal_records.append(tuple(dict(event) for event in events))
            # Intern equal result/next envelopes before ownership transfer so
            # the redundant payload is never deep-copied in the first place.
            source_results = normalized_groups["result_snapshot_metadata"]
            source_next = normalized_groups["next_snapshot_metadata"]
            for index, (result, next_state) in enumerate(zip(source_results, source_next)):
                if self._metadata_values_equal(result, next_state):
                    source_next[index] = result

            # One ownership boundary for the complete transition batch. A
            # shared deepcopy memo preserves aliases across all three groups.
            owned_decisions, owned_results, owned_next = copy.deepcopy((
                normalized_groups["snapshot_metadata"],
                source_results,
                source_next,
            ))
            self._metadata_records[self.ptr] = list(zip(
                owned_decisions, owned_results, owned_next
            ))
            self._temporal_records[self.ptr] = temporal_records
        else:
            self._metadata_records[self.ptr] = None
            self._temporal_records[self.ptr] = None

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

        for key, mask_tensor in masks_dict.items():

            mask_tensor = self._to_tensor(
                mask_tensor,
                dtype=torch.bool
            )

            # --------------------------------------------------------
            # Se a máscara ainda não existe, cria dinamicamente.
            # --------------------------------------------------------

            if key not in self.masks:

                if mask_tensor.ndim < 2:
                    raise ValueError(
                        f"Máscara '{key}' inválida. "
                        f"Esperado pelo menos 2 dimensões."
                    )

                self.masks[key] = torch.zeros(
                    (
                        self.num_steps,
                        self.num_envs,
                        *mask_tensor.shape[1:]
                    ),
                    dtype=torch.bool,
                    device=self.device
                )

            # --------------------------------------------------------
            # Validação
            # --------------------------------------------------------

            expected_shape = (
                self.num_envs,
                *self.masks[key].shape[2:]
            )

            if tuple(mask_tensor.shape) != expected_shape:

                raise ValueError(
                    f"Shape inválido para máscara '{key}': "
                    f"recebido={tuple(mask_tensor.shape)}, "
                    f"esperado={expected_shape}"
                )

            self.masks[key][self.ptr].copy_(mask_tensor)

        # Commit cross-step causal state only after the whole transition,
        # including masks and tensors, has passed validation and storage.
        for agent_key, temporal_state in temporal_seen_updates.items():
            self._temporal_seen_by_agent[agent_key] = temporal_state

        # ============================================================
        # PRÓXIMO PASSO
        # ============================================================

        self.ptr += 1

    @property
    def snapshot_metadata(self):
        return [None if rows is None else copy.deepcopy([row[0] for row in rows])
                for rows in self._metadata_records]

    @property
    def next_snapshot_metadata(self):
        return [None if rows is None else copy.deepcopy([row[2] for row in rows])
                for rows in self._metadata_records]

    @property
    def temporal_events(self):
        return [None if rows is None else copy.deepcopy([list(events) for events in rows])
                for rows in self._temporal_records]

    @property
    def result_snapshot_metadata(self):
        result = [None if rows is None else copy.deepcopy([row[1] for row in rows])
                  for rows in self._metadata_records]
        for step_index, rows in enumerate(result):
            if rows is not None and self._temporal_records[step_index] is not None:
                for env_index, row in enumerate(rows):
                    row["temporal_events"] = list(self._temporal_records[step_index][env_index])
        return result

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
            lobby_index = env_index // 8
            player_index = env_index % 8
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
        rows = self._metadata_records[step_index]
        if rows is None:
            return None
        decision, result, next_state = rows[env_index]
        temporal_rows = self._temporal_records[step_index]
        return copy.deepcopy({
            "snapshot_metadata": decision,
            "result_snapshot_metadata": {
                **result,
                "temporal_events": list(temporal_rows[env_index]) if temporal_rows is not None else [],
            },
            "next_snapshot_metadata": next_state,
        })

    @staticmethod
    def _metadata_values_equal(left, right):
        """Compare JSON-like metadata while short-circuiting shared immutable subtrees."""
        if left is right:
            return True

        if isinstance(left, dict) and isinstance(right, dict):
            if left.keys() != right.keys():
                return False
            return all(
                RolloutBuffer._metadata_values_equal(left[key], right[key])
                for key in left
            )

        if isinstance(left, list) and isinstance(right, list):
            if len(left) != len(right):
                return False
            return all(
                RolloutBuffer._metadata_values_equal(left_value, right_value)
                for left_value, right_value in zip(left, right)
            )

        if isinstance(left, tuple) and isinstance(right, tuple):
            if len(left) != len(right):
                return False
            return all(
                RolloutBuffer._metadata_values_equal(left_value, right_value)
                for left_value, right_value in zip(left, right)
            )

        try:
            result = left == right
            return result if isinstance(result, bool) else False
        except (TypeError, ValueError):
            return False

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
        include_metadata=False,
    ):
        """
        Gera mini-lotes contendo exclusivamente transições válidas.

        Full snapshot metadata is excluded by default because PPO optimizes
        only tensor/semantic inputs. Diagnostic callers may opt in; that view
        reuses buffer-owned rows and must be treated as read-only.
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

        flat_masks = {
            key: tensor[:steps].reshape(
                total_transitions,
                *tensor.shape[2:]
            )
            for key, tensor in self.masks.items()
        }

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

            batch_snapshot_metadata = None
            batch_result_metadata = None
            batch_next_metadata = None
            batch_temporal_events = None
            batch_native_metadata = None
            if include_metadata:
                # Decode flattened indices only for explicit diagnostic consumers.
                metadata_indices = tuple(
                    divmod(int(flat_index), self.num_envs)
                    for flat_index in batch_idx.detach().cpu().tolist()
                )
                if self._native_metadata_records[0] is not None:
                    batch_native_metadata = tuple(
                        (
                            self._native_metadata_records[step_index],
                            env_index // 8,
                            env_index % 8,
                        )
                        for step_index, env_index in metadata_indices
                    )
                else:
                    metadata_rows = tuple(
                        self._metadata_records[step_index][env_index]
                        for step_index, env_index in metadata_indices
                    )
                    batch_snapshot_metadata = tuple(row[0] for row in metadata_rows)
                    batch_result_metadata = tuple(row[1] for row in metadata_rows)
                    batch_next_metadata = tuple(row[2] for row in metadata_rows)
                    batch_temporal_events = tuple(
                        self._temporal_records[step_index][env_index]
                        if self._temporal_records[step_index] is not None else ()
                        for step_index, env_index in metadata_indices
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
            if batch_snapshot_metadata is not None:
                semantic_batch["identities"] = [
                    row.get("semantic_identity") for row in batch_snapshot_metadata
                ]
                semantic_batch["entity_identity"] = [
                    row.get("semantic_entity_identity") for row in batch_snapshot_metadata
                ]
                semantic_batch["hashes"] = [
                    row.get("semantic_projection_hash") for row in batch_snapshot_metadata
                ]
                semantic_batch["contract_id"] = batch_snapshot_metadata[0].get(
                    "semantic_projection_contract_id"
                )
                semantic_batch["contract_hash"] = batch_snapshot_metadata[0].get(
                    "semantic_projection_contract_hash"
                )
                if any(
                    row.get("semantic_projection_contract_id") != semantic_batch["contract_id"]
                    or row.get("semantic_projection_contract_hash") != semantic_batch["contract_hash"]
                    for row in batch_snapshot_metadata
                ):
                    raise RuntimeError("Semantic contract drift inside PPO minibatch.")

            yield {
                "obs": flat_obs[batch_idx],
                "actions": flat_actions[batch_idx],
                "logprobs": flat_logprobs[batch_idx],
                "advantages": batch_advantages,
                "returns": flat_returns[batch_idx],
                "values": flat_values[batch_idx],
                "semantic_state": semantic_batch,
                "masks": {
                    key: value[batch_idx]
                    for key, value in flat_masks.items()
                },
                "snapshot_metadata": batch_snapshot_metadata,
                "result_snapshot_metadata": batch_result_metadata,
                "next_snapshot_metadata": batch_next_metadata,
                "temporal_events": batch_temporal_events,
                "native_metadata": batch_native_metadata,
            }

    @staticmethod
    def _metadata_for_batch(metadata_by_step, transition_indices):
        """Return read-only references to buffer-owned diagnostic metadata rows.

        The buffer isolates stored rows from caller mutation at insertion time.
        Minibatch consumers must treat returned rows and nested mappings as
        read-only. PPO does not consume these envelopes; this view is retained
        for diagnostics and compatibility without cloning native snapshots
        for every minibatch/epoch.
        """
        if not metadata_by_step or metadata_by_step[0] is None:
            return None
        result = []
        for step_index, env_index in transition_indices:
            step_metadata = metadata_by_step[step_index]
            if step_metadata is None:
                raise RuntimeError("Metadata parcial dentro do RolloutBuffer.")
            result.append(step_metadata[env_index])
        return tuple(result)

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
            self._metadata_records[index] = None
            self._native_metadata_records[index] = None
            self._temporal_records[index] = None
        self._temporal_seen_by_agent.clear()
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