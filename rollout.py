from collections.abc import Mapping, Sequence
from math import prod

import numpy as np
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
        # Each populated row maps to its latest strategy boundary without GPU scalar reads.
        self._strategy_source_indices = {}
        self._latest_strategy_source_indices = [None for _ in range(self.num_envs)]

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
        self.composition_candidate_features = torch.zeros(
            (self.num_steps, self.num_envs, 32, 16),
            dtype=torch.float32, device=self.device,
        )
        self.composition_candidate_mask = torch.zeros(
            (self.num_steps, self.num_envs, 32),
            dtype=torch.bool, device=self.device,
        )
        self.composition_candidate_identities = [
            [[None for _ in range(32)] for _ in range(self.num_envs)]
            for _ in range(self.num_steps)
        ]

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
        self.strategy_logits = torch.zeros(
            (self.num_steps, self.num_envs, len(STRATEGY_CHOICES)),
            dtype=torch.float32, device=self.device,
        )
        self.strategy_probabilities = torch.zeros_like(self.strategy_logits)
        self.strategy_masks = torch.zeros(
            (self.num_steps, self.num_envs, len(STRATEGY_CHOICES)),
            dtype=torch.bool, device=self.device,
        )
        self.strategy_context = torch.zeros(
            (self.num_steps, self.num_envs, 2), dtype=torch.float32, device=self.device
        )
        self.strategy_novelty = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        self.strategy_boundary_reason = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.long, device=self.device
        )
        self.strategy_decision_valid = torch.zeros_like(self.trajectory_valid)
        self.composition_actions = torch.full(
            (self.num_steps, self.num_envs), -1, dtype=torch.long, device=self.device
        )
        self.composition_logprobs = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        self.composition_logits = torch.zeros(
            (self.num_steps, self.num_envs, 32), dtype=torch.float32, device=self.device
        )
        self.composition_probabilities = torch.zeros_like(self.composition_logits)
        self.composition_decision_valid = torch.zeros_like(self.trajectory_valid)
        self.active_composition_features = torch.zeros(
            (self.num_steps, self.num_envs, 16), dtype=torch.float32, device=self.device
        )
        self.target_level_actions = torch.full(
            (self.num_steps, self.num_envs), -1, dtype=torch.long, device=self.device
        )
        self.target_level_logprobs = torch.zeros(
            (self.num_steps, self.num_envs), dtype=torch.float32, device=self.device
        )
        self.target_level_logits = torch.zeros(
            (self.num_steps, self.num_envs, 10), dtype=torch.float32, device=self.device
        )
        self.target_level_probabilities = torch.zeros_like(self.target_level_logits)
        self.target_level_masks = torch.zeros(
            (self.num_steps, self.num_envs, 10), dtype=torch.bool, device=self.device
        )
        self.target_level_decision_valid = torch.zeros_like(self.trajectory_valid)
        self.active_target_levels = torch.full(
            (self.num_steps, self.num_envs), UNKNOWN_TARGET_LEVEL,
            dtype=torch.long, device=self.device,
        )
        self.active_strategies = torch.full_like(
            self.strategy_actions, UNKNOWN_STRATEGY
        )
        self.previous_strategies = torch.full_like(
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
        # Strategic-only reward ownership is separate from concrete action reward.
        # Delayed strategic-coherence credit is transferred here exactly once.
        self.strategy_rewards = torch.zeros_like(self.strategy_advantages)
        self.strategy_returns = torch.zeros_like(self.strategy_advantages)
        self.composition_plan_identities = [
            [None for _ in range(self.num_envs)] for _ in range(self.num_steps)
        ]
        self._hierarchical_metadata_present = None
        self._has_strategic_decisions = False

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

    def _store_hierarchical_decision(self, payload, episode_start):
        self.strategy_rewards[self.ptr].zero_()
        present = payload is not None
        if (
            self._hierarchical_metadata_present is not None
            and self._hierarchical_metadata_present != present
        ):
            raise ValueError("A rollout cannot mix action-only and hierarchical decision rows.")

        if not present:
            if self._hierarchical_metadata_present is None:
                self._hierarchical_metadata_present = False
            self.strategy_actions[self.ptr].fill_(UNKNOWN_STRATEGY)
            self.strategy_logprobs[self.ptr].zero_()
            self.strategy_logits[self.ptr].zero_()
            self.strategy_probabilities[self.ptr].zero_()
            self.strategy_masks[self.ptr].zero_()
            self.strategy_context[self.ptr].zero_()
            self.strategy_novelty[self.ptr].zero_()
            self.strategy_boundary_reason[self.ptr].zero_()
            self.strategy_decision_valid[self.ptr].zero_()
            self.composition_actions[self.ptr].fill_(-1)
            self.composition_logprobs[self.ptr].zero_()
            self.composition_logits[self.ptr].zero_()
            self.composition_probabilities[self.ptr].zero_()
            self.composition_decision_valid[self.ptr].zero_()
            self.active_composition_features[self.ptr].zero_()
            self.target_level_actions[self.ptr].fill_(-1)
            self.target_level_logprobs[self.ptr].zero_()
            self.target_level_logits[self.ptr].zero_()
            self.target_level_probabilities[self.ptr].zero_()
            self.target_level_masks[self.ptr].zero_()
            self.target_level_decision_valid[self.ptr].zero_()
            self.active_target_levels[self.ptr].fill_(UNKNOWN_TARGET_LEVEL)
            self.active_strategies[self.ptr].fill_(UNKNOWN_STRATEGY)
            self.previous_strategies[self.ptr].fill_(UNKNOWN_STRATEGY)
            self.composition_plan_versions[self.ptr].fill_(UNKNOWN_PLAN_VERSION)
            self.target_levels[self.ptr].fill_(UNKNOWN_TARGET_LEVEL)
            self.plan_transition[self.ptr].zero_()
            self.strategy_transition[self.ptr].zero_()
            self.composition_plan_identities[self.ptr] = [None] * self.num_envs
            for agent in range(self.num_envs):
                self._latest_strategy_source_indices[agent] = None
                self._strategy_source_indices[(self.ptr, agent)] = None
            return

        if not isinstance(payload, Mapping):
            raise TypeError("hierarchical_decision must be a mapping.")
        if (
            payload.get("contract_id") != HIERARCHICAL_ROLLOUT_CONTRACT_ID
            or payload.get("contract_version") != HIERARCHICAL_ROLLOUT_CONTRACT_VERSION
        ):
            raise ValueError("Unsupported hierarchical rollout decision contract.")

        tensor_fields = {
            "strategy_actions": (self.strategy_actions, torch.long),
            "strategy_logprobs": (self.strategy_logprobs, torch.float32),
            "strategy_logits": (self.strategy_logits, torch.float32),
            "strategy_probabilities": (self.strategy_probabilities, torch.float32),
            "strategy_masks": (self.strategy_masks, torch.bool),
            "strategy_context": (self.strategy_context, torch.float32),
            "strategy_novelty": (self.strategy_novelty, torch.float32),
            "strategy_boundary_reason": (self.strategy_boundary_reason, torch.long),
            "strategy_decision_valid": (self.strategy_decision_valid, torch.bool),
            "composition_actions": (self.composition_actions, torch.long),
            "composition_logprobs": (self.composition_logprobs, torch.float32),
            "composition_logits": (self.composition_logits, torch.float32),
            "composition_probabilities": (self.composition_probabilities, torch.float32),
            "composition_decision_valid": (self.composition_decision_valid, torch.bool),
            "active_composition_features": (self.active_composition_features, torch.float32),
            "target_level_actions": (self.target_level_actions, torch.long),
            "target_level_logprobs": (self.target_level_logprobs, torch.float32),
            "target_level_logits": (self.target_level_logits, torch.float32),
            "target_level_probabilities": (self.target_level_probabilities, torch.float32),
            "target_level_masks": (self.target_level_masks, torch.bool),
            "target_level_decision_valid": (self.target_level_decision_valid, torch.bool),
            "active_target_levels": (self.active_target_levels, torch.long),
            "active_strategies": (self.active_strategies, torch.long),
            "previous_strategies": (self.previous_strategies, torch.long),
            "composition_plan_versions": (self.composition_plan_versions, torch.long),
            "target_levels": (self.target_levels, torch.long),
            "plan_transition": (self.plan_transition, torch.bool),
            "strategy_transition": (self.strategy_transition, torch.bool),
        }
        values = {}
        for name, (storage, dtype) in tensor_fields.items():
            optional_fields = {
                "strategy_context", "strategy_novelty", "strategy_boundary_reason",
                "strategy_logits", "strategy_probabilities",
                "composition_logits", "composition_probabilities",
                "composition_actions", "composition_logprobs", "composition_decision_valid",
                "active_composition_features", "target_level_actions", "target_level_logprobs",
                "target_level_logits", "target_level_probabilities", "target_level_masks",
                "target_level_decision_valid", "active_target_levels",
            }
            if name not in payload and name not in optional_fields:
                raise ValueError(f"hierarchical_decision is missing {name}.")
            raw_value = payload.get(name)
            if raw_value is None and name == "strategy_context":
                raw_value = torch.zeros(
                    (self.num_envs, 2), dtype=torch.float32, device=self.device
                )
            elif raw_value is None and name in {"strategy_logits", "strategy_probabilities"}:
                raw_value = torch.zeros(
                    (self.num_envs, len(STRATEGY_CHOICES)),
                    dtype=torch.float32, device=self.device,
                )
            elif raw_value is None and name in {"composition_logits", "composition_probabilities"}:
                raw_value = torch.zeros(
                    (self.num_envs, 32), dtype=torch.float32, device=self.device
                )
            elif raw_value is None and name == "composition_actions":
                raw_value = torch.full(
                    (self.num_envs,), -1, dtype=torch.long, device=self.device
                )
            elif raw_value is None and name == "composition_decision_valid":
                raw_value = torch.zeros(self.num_envs, dtype=torch.bool, device=self.device)
            elif raw_value is None and name == "composition_logprobs":
                raw_value = torch.zeros(self.num_envs, dtype=torch.float32, device=self.device)
            elif raw_value is None and name == "active_composition_features":
                raw_value = torch.zeros((self.num_envs, 16), dtype=torch.float32, device=self.device)
            elif raw_value is None and name in {"target_level_logits", "target_level_probabilities"}:
                raw_value = torch.zeros((self.num_envs, 10), dtype=torch.float32, device=self.device)
            elif raw_value is None and name == "target_level_masks":
                raw_value = torch.zeros((self.num_envs, 10), dtype=torch.bool, device=self.device)
            elif raw_value is None and name == "target_level_actions":
                raw_value = torch.full((self.num_envs,), -1, dtype=torch.long, device=self.device)
            elif raw_value is None and name == "target_level_logprobs":
                raw_value = torch.zeros(self.num_envs, dtype=torch.float32, device=self.device)
            elif raw_value is None and name == "target_level_decision_valid":
                raw_value = torch.zeros(self.num_envs, dtype=torch.bool, device=self.device)
            elif raw_value is None and name == "active_target_levels":
                raw_value = torch.full((self.num_envs,), UNKNOWN_TARGET_LEVEL, dtype=torch.long, device=self.device)
            elif raw_value is None and name == "strategy_novelty":
                raw_value = torch.zeros(self.num_envs, dtype=torch.float32, device=self.device)
            elif raw_value is None and name == "strategy_boundary_reason":
                raw_value = self._to_tensor(
                    payload["strategy_decision_valid"], dtype=torch.long
                )
            value = self._to_tensor(raw_value, dtype=dtype)
            expected_shape = (self.num_envs, *storage.shape[2:])
            if tuple(value.shape) != expected_shape:
                raise ValueError(
                    f"hierarchical_decision.{name} must have shape {expected_shape}; "
                    f"received {tuple(value.shape)}."
                )
            values[name] = value
        # Validate the compact per-agent sidecar with one device-to-host
        # synchronization, rather than synchronizing once per field/player.
        validation_columns = [
            values["strategy_actions"].to(dtype=torch.float64).unsqueeze(1),
            values["strategy_logprobs"].to(dtype=torch.float64).unsqueeze(1),
            values["strategy_masks"].to(dtype=torch.float64),
            values["strategy_decision_valid"].to(dtype=torch.float64).unsqueeze(1),
            values["active_strategies"].to(dtype=torch.float64).unsqueeze(1),
            values["previous_strategies"].to(dtype=torch.float64).unsqueeze(1),
            values["composition_plan_versions"].to(dtype=torch.float64).unsqueeze(1),
            values["target_levels"].to(dtype=torch.float64).unsqueeze(1),
            values["plan_transition"].to(dtype=torch.float64).unsqueeze(1),
            values["strategy_transition"].to(dtype=torch.float64).unsqueeze(1),
            self.optimization_valid[self.ptr].to(dtype=torch.float64).unsqueeze(1),
            episode_start.to(dtype=torch.float64).unsqueeze(1),
        ]
        if self.ptr > 0 and self._hierarchical_metadata_present:
            previous_columns = [
                self.active_strategies[self.ptr - 1].to(dtype=torch.float64).unsqueeze(1),
                self.composition_plan_versions[self.ptr - 1].to(dtype=torch.float64).unsqueeze(1),
                self.target_levels[self.ptr - 1].to(dtype=torch.float64).unsqueeze(1),
            ]
        else:
            previous_columns = [
                torch.full((self.num_envs, 1), UNKNOWN_STRATEGY, dtype=torch.float64, device=self.device),
                torch.full((self.num_envs, 1), UNKNOWN_PLAN_VERSION, dtype=torch.float64, device=self.device),
                torch.full((self.num_envs, 1), UNKNOWN_TARGET_LEVEL, dtype=torch.float64, device=self.device),
            ]
        packed = torch.cat(
            validation_columns + previous_columns
            + [
                values["strategy_context"].to(dtype=torch.float64),
                values["strategy_boundary_reason"].to(dtype=torch.float64).unsqueeze(1),
                values["strategy_novelty"].to(dtype=torch.float64).unsqueeze(1),
            ],
            dim=1,
        ).detach().cpu().numpy()
        if (
            not np.isfinite(packed[:, 19:21]).all()
            or np.any((packed[:, 19] < 0.0) | (packed[:, 19] > 2.0))
            or np.any((packed[:, 20] < -1.0) | (packed[:, 20] > 1.0))
        ):
            raise ValueError("hierarchical strategy_context must contain bounded finite age/outcome values.")
        if not np.isfinite(packed[:, 22]).all() or np.any(packed[:, 22] < 0.0):
            raise ValueError("hierarchical strategy novelty must be finite and non-negative.")

        strategy_actions = packed[:, 0].astype(np.int64)
        strategy_logprobs = packed[:, 1]
        strategy_masks = packed[:, 2:2 + len(STRATEGY_CHOICES)] > 0.5
        decision_valid = packed[:, 7] > 0.5
        active_strategies = packed[:, 8].astype(np.int64)
        previous_strategies = packed[:, 9].astype(np.int64)
        plan_versions = packed[:, 10].astype(np.int64)
        target_levels = packed[:, 11].astype(np.int64)
        plan_transition = packed[:, 12] > 0.5
        strategy_transition = packed[:, 13] > 0.5
        boundary_reasons = packed[:, 21].astype(np.int64)
        if np.any(packed[:, 21] != boundary_reasons):
            raise ValueError("strategy_boundary_reason must contain integer reason codes.")
        optimization_valid = packed[:, 14] > 0.5
        episode_start_np = packed[:, 15] > 0.5
        previous_active = packed[:, 16].astype(np.int64)
        previous_versions = packed[:, 17].astype(np.int64)
        previous_targets = packed[:, 18].astype(np.int64)

        if not np.isfinite(strategy_logprobs).all():
            raise ValueError("hierarchical strategy log-probabilities must be finite.")
        strategy_logits = values["strategy_logits"].detach().cpu().numpy()
        strategy_probabilities = values["strategy_probabilities"].detach().cpu().numpy()
        diagnostics_present = (
            "strategy_logits" in payload and payload.get("strategy_logits") is not None
            and "strategy_probabilities" in payload
            and payload.get("strategy_probabilities") is not None
        )
        if not np.isfinite(strategy_logits).all() or not np.isfinite(strategy_probabilities).all():
            raise ValueError("strategy decision diagnostics must contain finite logits/probabilities.")
        if diagnostics_present:
            if np.any(strategy_probabilities < 0.0) or np.any(strategy_probabilities > 1.0):
                raise ValueError("strategy probabilities must be in [0, 1].")
            selected_decision_rows = np.flatnonzero(decision_valid)
            if selected_decision_rows.size:
                probability_sums = strategy_probabilities[selected_decision_rows].sum(axis=1)
                if not np.allclose(probability_sums, 1.0, rtol=1e-5, atol=1e-6):
                    raise ValueError("Each strategic decision must retain a normalized probability distribution.")
                selected_action_probs = strategy_probabilities[
                    selected_decision_rows, strategy_actions[selected_decision_rows]
                ]
                if np.any(selected_action_probs <= 0.0):
                    raise ValueError("Selected strategy must have positive recorded probability.")
            non_decision_probability_rows = np.flatnonzero(~decision_valid)
            if non_decision_probability_rows.size and np.any(
                strategy_probabilities[non_decision_probability_rows] != 0.0
            ):
                raise ValueError("Non-decision rows must not carry strategy probabilities.");
        if np.any(decision_valid & ~optimization_valid):
            raise ValueError("Strategic decisions must belong to optimization-valid rollout rows.")
        if np.any((strategy_actions < UNKNOWN_STRATEGY) | (strategy_actions >= len(STRATEGY_CHOICES))):
            raise ValueError("strategy_actions contains an unsupported strategy index.")
        if np.any((active_strategies < UNKNOWN_STRATEGY) | (active_strategies >= len(STRATEGY_CHOICES))):
            raise ValueError("active_strategies contains an unsupported strategy index.")
        if np.any((previous_strategies < UNKNOWN_STRATEGY) | (previous_strategies >= len(STRATEGY_CHOICES))):
            raise ValueError("previous_strategies contains an unsupported strategy index.")
        if np.any(plan_versions < UNKNOWN_PLAN_VERSION):
            raise ValueError("composition plan versions must be >= -1.")
        if np.any((target_levels != UNKNOWN_TARGET_LEVEL) & ((target_levels < 1) | (target_levels > 10))):
            raise ValueError("target_levels must be unknown (-1) or between 1 and 10.")
        if np.any((boundary_reasons < 0) | (boundary_reasons > 7)):
            raise ValueError("strategy_boundary_reason contains an unsupported reason code.")
        if np.any(decision_valid != (boundary_reasons > 0)):
            raise ValueError("strategy_boundary_reason must exactly identify strategic decision rows.")
        if np.any(strategy_transition & ~decision_valid):
            raise ValueError("strategy_transition requires a valid strategic decision.")
        if np.any(strategy_transition != (previous_strategies != active_strategies)):
            raise ValueError("strategy_transition must exactly mark pre-decision to active-strategy changes.")
        if np.any(~decision_valid & (previous_strategies != active_strategies)):
            raise ValueError("Active strategy may change only on a valid strategic decision row.")

        selected_rows = np.flatnonzero(decision_valid)
        has_decisions = bool(selected_rows.size)
        if has_decisions:
            selected_actions = strategy_actions[selected_rows]
            if np.any(selected_actions < 0) or np.any(selected_actions >= len(STRATEGY_CHOICES)):
                raise ValueError("Every strategic decision must select a supported strategy.")
            if not strategy_masks[selected_rows, selected_actions].all():
                raise ValueError("Every strategic action must be enabled by its strategy mask.")
            if not strategy_masks[selected_rows].any(axis=1).all():
                raise ValueError("A valid strategic decision must have at least one available strategy.")
            if not np.array_equal(active_strategies[selected_rows], selected_actions):
                raise ValueError("active_strategies must equal the selected strategy on decision rows.")

        non_decision_rows = np.flatnonzero(~decision_valid)
        if non_decision_rows.size:
            if np.any(strategy_actions[non_decision_rows] != UNKNOWN_STRATEGY):
                raise ValueError("Non-decision rows must use the unknown strategy-action sentinel.")
            if np.any(strategy_logprobs[non_decision_rows] != 0):
                raise ValueError("Non-decision rows must not carry a strategy log-probability.")
            if strategy_masks[non_decision_rows].any():
                raise ValueError("Strategy masks are only valid on strategic decision rows.")

        if not torch.isfinite(values["active_composition_features"]).all():
            raise ValueError("Active composition features must be finite.")
        if not torch.isfinite(values["target_level_logprobs"]).all() or not torch.isfinite(values["target_level_logits"]).all() or not torch.isfinite(values["target_level_probabilities"]).all():
            raise ValueError("Target-level policy diagnostics must be finite.")
        composition_actions = values["composition_actions"].detach().cpu().numpy()
        composition_logprobs = values["composition_logprobs"].detach().cpu().numpy()
        composition_decision_valid = values["composition_decision_valid"].detach().cpu().numpy()
        composition_logits = values["composition_logits"].detach().cpu().numpy()
        composition_probabilities = values["composition_probabilities"].detach().cpu().numpy()
        if np.any(composition_decision_valid & ~decision_valid):
            raise ValueError("Composition decisions must occur at a valid strategic decision boundary.")
        if not np.isfinite(composition_logprobs).all():
            raise ValueError("Composition decision log-probabilities must be finite.")
        if not np.isfinite(composition_logits).all() or not np.isfinite(composition_probabilities).all():
            raise ValueError("Composition decision diagnostics must be finite.")
        selected_composition_rows = np.flatnonzero(composition_decision_valid)
        if selected_composition_rows.size:
            selected_composition_actions = composition_actions[selected_composition_rows]
            if np.any((selected_composition_actions < 0) | (selected_composition_actions >= 32)):
                raise ValueError("Composition action index is outside the candidate sidecar.")
            legal_candidates = self.composition_candidate_mask[self.ptr][selected_composition_rows].detach().cpu().numpy()
            if not legal_candidates[np.arange(selected_composition_rows.size), selected_composition_actions].all():
                raise ValueError("Selected composition candidate is blocked by its stored mask.")
            selected_probabilities = composition_probabilities[
                selected_composition_rows, selected_composition_actions
            ]
            if np.any(selected_probabilities <= 0.0):
                raise ValueError("Selected composition candidate must have positive recorded probability.")
            if not np.allclose(
                composition_probabilities[selected_composition_rows].sum(axis=1),
                1.0, rtol=1e-5, atol=1e-6,
            ):
                raise ValueError("Composition candidate probabilities must be normalized.")
        non_composition_rows = np.flatnonzero(~composition_decision_valid)
        if non_composition_rows.size and (
            np.any(composition_actions[non_composition_rows] != -1)
            or np.any(composition_logprobs[non_composition_rows] != 0.0)
            or np.any(composition_probabilities[non_composition_rows] != 0.0)
        ):
            raise ValueError("Non-decision rows must not carry composition policy payloads.")

        target_level_actions = values["target_level_actions"].detach().cpu().numpy()
        target_level_logprobs = values["target_level_logprobs"].detach().cpu().numpy()
        target_level_decision_valid = values["target_level_decision_valid"].detach().cpu().numpy()
        target_level_probabilities = values["target_level_probabilities"].detach().cpu().numpy()
        target_level_masks = values["target_level_masks"].detach().cpu().numpy()
        active_target_levels = values["active_target_levels"].detach().cpu().numpy()
        if np.any(target_level_decision_valid & ~decision_valid):
            raise ValueError("Target-level decisions must occur at a valid strategic decision boundary.")
        if np.any((active_target_levels != UNKNOWN_TARGET_LEVEL) & ((active_target_levels < 1) | (active_target_levels > 10))):
            raise ValueError("Active target levels must be unknown (-1) or between 1 and 10.")
        selected_target_rows = np.flatnonzero(target_level_decision_valid)
        if selected_target_rows.size:
            selected_levels = target_level_actions[selected_target_rows]
            if np.any((selected_levels < 1) | (selected_levels > 10)):
                raise ValueError("Target-level action must be an integer from 1 through 10.")
            if not target_level_masks[
                selected_target_rows, selected_levels - 1
            ].all():
                raise ValueError("Selected target level is blocked by its stored legal-level mask.")
            if not target_level_masks[selected_target_rows].any(axis=1).all():
                raise ValueError("Every target-level decision must retain at least one legal level.")
            if np.any(target_level_probabilities[selected_target_rows, selected_levels - 1] <= 0.0):
                raise ValueError("Selected target level must have positive recorded probability.")
            if np.any(
                target_level_probabilities[selected_target_rows][~target_level_masks[selected_target_rows]] != 0.0
            ):
                raise ValueError("Illegal target levels must have zero recorded probability.")
            if not np.allclose(
                target_level_probabilities[selected_target_rows].sum(axis=1),
                1.0, rtol=1e-5, atol=1e-6,
            ):
                raise ValueError("Target-level probabilities must be normalized.")
            if not np.array_equal(active_target_levels[selected_target_rows], selected_levels):
                raise ValueError("Active target levels must equal the selected level on decision rows.")
        non_target_rows = np.flatnonzero(~target_level_decision_valid)
        if non_target_rows.size and (
            np.any(target_level_actions[non_target_rows] != -1)
            or np.any(target_level_logprobs[non_target_rows] != 0.0)
            or np.any(target_level_probabilities[non_target_rows] != 0.0)
            or target_level_masks[non_target_rows].any()
        ):
            raise ValueError("Non-decision rows must not carry target-level policy payloads.")

        identities = payload.get("composition_plan_identities")
        if (
            not isinstance(identities, Sequence)
            or isinstance(identities, (str, bytes))
            or len(identities) != self.num_envs
        ):
            raise ValueError("composition_plan_identities must contain one identity per agent.")
        normalized_identities = []
        for index, identity in enumerate(identities):
            if identity is not None and (
                not isinstance(identity, str)
                or len(identity) != 64
                or any(character not in "0123456789abcdef" for character in identity.lower())
            ):
                raise ValueError("Composition plan identities must be SHA-256 hex strings or None.")
            if identity is None and plan_versions[index] != UNKNOWN_PLAN_VERSION:
                raise ValueError("Missing composition identity requires an unknown plan version.")
            if identity is not None and plan_versions[index] < 0:
                raise ValueError("A known composition identity requires a non-negative plan version.")
            normalized_identities.append(identity.lower() if identity is not None else None)

        if self.ptr > 0 and self._hierarchical_metadata_present:
            previous_identities = self.composition_plan_identities[self.ptr - 1]
            for agent in range(self.num_envs):
                if episode_start_np[agent]:
                    continue
                current_plan_changed = (
                    previous_identities[agent] != normalized_identities[agent]
                    or previous_versions[agent] != plan_versions[agent]
                    or previous_targets[agent] != target_levels[agent]
                )
                if current_plan_changed and not plan_transition[agent]:
                    raise ValueError("Composition plan changed without a plan_transition marker.")
                if plan_transition[agent] and not current_plan_changed:
                    raise ValueError("plan_transition was set without a composition plan revision.")
                if (
                    plan_transition[agent]
                    and plan_versions[agent] >= 0
                    and previous_versions[agent] >= 0
                    and plan_versions[agent] <= previous_versions[agent]
                ):
                    raise ValueError("Composition plan revisions must increase the plan version.")
                if previous_strategies[agent] != previous_active[agent]:
                    raise ValueError("previous_strategies does not match the preceding active strategy.")
                strategy_changed = previous_active[agent] != active_strategies[agent]
                if strategy_changed != strategy_transition[agent]:
                    raise ValueError("Active strategy changes and strategy_transition markers are inconsistent.")
                if strategy_changed and not decision_valid[agent]:
                    raise ValueError("Active strategy may change only on a valid strategic decision row.")

        for name, value in values.items():
            getattr(self, name)[self.ptr].copy_(value)
        self.composition_plan_identities[self.ptr] = normalized_identities
        for agent in range(self.num_envs):
            if episode_start_np[agent]:
                self._latest_strategy_source_indices[agent] = None
            if decision_valid[agent]:
                self._latest_strategy_source_indices[agent] = (self.ptr, agent)
            self._strategy_source_indices[(self.ptr, agent)] = self._latest_strategy_source_indices[agent]
        if has_decisions:
            self._has_strategic_decisions = True
        if self._hierarchical_metadata_present is None:
            self._hierarchical_metadata_present = True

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
        hierarchical_decision=None,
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
            optimization_valid = self.optimization_valid[self.ptr]
            optimization_valid.fill_(True)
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
        raw_candidate_features = semantic_state.get("composition_candidate_features")
        raw_candidate_mask = semantic_state.get("composition_candidate_mask")
        if raw_candidate_features is None and raw_candidate_mask is None:
            # The destination row is already allocated; clear it in place
            # instead of allocating temporary all-zero carriers every step.
            self.composition_candidate_features[self.ptr].zero_()
            self.composition_candidate_mask[self.ptr].zero_()
            candidate_identities = [[None for _ in range(32)] for _ in range(self.num_envs)]
            candidate_features = candidate_mask = None
        else:
            candidate_features = self._to_tensor(raw_candidate_features, dtype=torch.float32)
            candidate_mask = self._to_tensor(raw_candidate_mask, dtype=torch.bool)
            if tuple(candidate_features.shape) != (self.num_envs, 32, 16):
                raise ValueError("composition candidate features have an incompatible shape")
            if tuple(candidate_mask.shape) != (self.num_envs, 32):
                raise ValueError("composition candidate mask has an incompatible shape")
            if not torch.isfinite(candidate_features).all():
                raise ValueError("composition candidate features contain NaN or infinity")
            if bool((candidate_features.masked_select(~candidate_mask.unsqueeze(-1))).abs().gt(0).any()):
                raise ValueError("Unavailable composition candidate slots must remain zero.")
            candidate_identities = semantic_state.get("composition_candidate_identities")
            if (
                not isinstance(candidate_identities, Sequence)
                or len(candidate_identities) != self.num_envs
                or any(not isinstance(row, Sequence) or len(row) != 32 for row in candidate_identities)
            ):
                raise ValueError("composition candidate identities are not aligned with rollout agents.")
        if candidate_features is not None:
            self.composition_candidate_features[self.ptr].copy_(candidate_features)
            self.composition_candidate_mask[self.ptr].copy_(candidate_mask)
        self.composition_candidate_identities[self.ptr] = [
            list(row) for row in candidate_identities
        ]

        if native_metadata_present:
            if not isinstance(native_metadata, Mapping):
                raise TypeError("native_metadata must be a mapping.")
            metadata_version = native_metadata.get("contract_version")
            if (
                native_metadata.get("contract_id") != "tft.native-rollout-transition"
                or metadata_version not in (3, 4)
            ):
                raise ValueError("Unsupported native rollout transition contract.")
            if metadata_version == 4 and (
                native_metadata.get("reward_contract_id") != "tft.ppo.native-reward-components"
                or native_metadata.get("reward_contract_version") != 1
                or native_metadata.get("reward_components_validated") is not True
            ):
                raise ValueError("Unsupported native rollout reward contract.")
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
            reward_components = native_metadata.get("reward_components")
            if self.num_envs % PLAYERS_PER_LOBBY != 0:
                raise ValueError("Native rollout agents must be grouped in complete eight-player lobbies.")
            lobby_count = self.num_envs // PLAYERS_PER_LOBBY
            if metadata_version == 4:
                if not isinstance(reward_components, Mapping):
                    raise TypeError("Native rollout reward_components must be a mapping.")
                expected_reward_shape = (lobby_count, PLAYERS_PER_LOBBY)
                for reward_name in ("total", "action", "combat", "placement"):
                    reward_values = reward_components.get(reward_name)
                    if (
                        not isinstance(reward_values, np.ndarray)
                        or reward_values.dtype != np.float32
                        or reward_values.shape != expected_reward_shape
                        or not reward_values.flags.c_contiguous
                    ):
                        raise ValueError(
                            f"Native rollout reward component {reward_name!r} is invalid or misaligned."
                        )
            elif reward_components is not None:
                raise ValueError("Native rollout v3 cannot contain unversioned reward components.")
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
            if metadata_version == 4:
                # Retain only the compact four-vector owner created by the
                # transition builder; the large native auto-reset owner is not pinned.
                self._native_metadata_records[self.ptr]["reward_components"] = reward_components
                self._native_metadata_records[self.ptr]["reward_contract_id"] = native_metadata["reward_contract_id"]
                self._native_metadata_records[self.ptr]["reward_contract_version"] = native_metadata["reward_contract_version"]
                self._native_metadata_records[self.ptr]["reward_components_validated"] = native_metadata["reward_components_validated"]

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
            self.recurrent_states[self.ptr].zero_()
        else:
            recurrent_state = self._to_tensor(recurrent_state, dtype=torch.float32)
            if tuple(recurrent_state.shape) != (self.num_envs, self.recurrent_hidden_size):
                raise ValueError(f"Recurrent state must have shape [num_agents, {self.recurrent_hidden_size}]")
            self.recurrent_states[self.ptr].copy_(recurrent_state)
        if episode_start is None:
            self.episode_starts[self.ptr].zero_()
        else:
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
        self._store_hierarchical_decision(hierarchical_decision, episode_start)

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

    def resolve_strategy_decision_source(self, step_index, env_index):
        """Return the latest same-episode strategy boundary for a populated action row."""
        if not 0 <= step_index < self.ptr:
            raise IndexError("strategy source step is outside the populated rollout")
        if not 0 <= env_index < self.num_envs:
            raise IndexError("strategy source agent is outside the rollout")
        return self._strategy_source_indices.get((int(step_index), int(env_index)))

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

    def adjust_strategy_reward(self, step_index, env_index, delta):
        """Adjust a strategic-decision reward row before segment GAE/optimization."""
        import math

        if isinstance(step_index, bool) or not isinstance(step_index, int) or not 0 <= step_index < self.ptr:
            raise IndexError("strategy reward step is outside the populated rollout")
        if isinstance(env_index, bool) or not isinstance(env_index, int) or not 0 <= env_index < self.num_envs:
            raise IndexError("strategy reward agent is outside the rollout")
        if not bool(self.strategy_decision_valid[step_index, env_index]):
            raise ValueError("strategy reward must target a valid strategic decision row")
        if isinstance(delta, bool) or not isinstance(delta, (int, float)) or not math.isfinite(float(delta)):
            raise ValueError("strategy reward adjustment delta must be finite")
        updated = self.strategy_rewards[step_index, env_index] + float(delta)
        if not bool(torch.isfinite(updated)):
            raise ValueError("strategy reward adjustment would produce a non-finite value")
        self.strategy_rewards[step_index, env_index] = updated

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
            action_context = native["action_contexts"][lobby_index]
            action_events = action_context.get("action_outcome_events", ())
            action_event = (
                action_events[player_index]
                if isinstance(action_events, Sequence) and len(action_events) == PLAYERS_PER_LOBBY
                else None
            )
            decision_identity = native["decision_identities"][env_index]
            outcome_player_sequences = action_context.get("player_decision_sequences")
            if (
                not isinstance(outcome_player_sequences, Sequence)
                or isinstance(outcome_player_sequences, (str, bytes))
                or len(outcome_player_sequences) != PLAYERS_PER_LOBBY
                or action_context.get("engine_instance_id") != decision_identity.get("engine_instance_id")
                or action_context.get("episode_id") != decision_identity.get("episode_id")
            ):
                raise ValueError("Native outcome snapshot identity is incomplete or belongs to another episode.")
            outcome_snapshot_identity = {
                "engine_instance_id": action_context.get("engine_instance_id"),
                "episode_id": action_context.get("episode_id"),
                "decision_sequence": action_context.get("decision_sequence"),
                "player_decision_sequence": outcome_player_sequences[player_index],
                "player_id": decision_identity.get("player_id"),
                "round": action_context.get("round"),
                "stage": action_context.get("stage"),
            }
            if isinstance(action_event, Mapping):
                expected_event_id = (
                    f"{decision_identity.get('engine_instance_id')}/episode/"
                    f"{decision_identity.get('episode_id')}/decision/"
                    f"{decision_identity.get('player_decision_sequence')}/player/"
                    f"{decision_identity.get('player_id')}/action"
                )
                if (
                    action_event.get("event_id") != expected_event_id
                    or action_event.get("engine_instance_id") != decision_identity.get("engine_instance_id")
                    or action_event.get("episode_id") != decision_identity.get("episode_id")
                    or action_event.get("player_id") != decision_identity.get("player_id")
                    or action_event.get("source_player_decision_sequence") != decision_identity.get("player_decision_sequence")
                    or action_event.get("outcome_player_decision_sequence") != outcome_player_sequences[player_index]
                ):
                    raise ValueError("Native action outcome event does not match the exact PPO transition identity.")
            reward_values = native.get("reward_components")
            return {
                "native_metadata": native,
                "lobby_index": lobby_index,
                "player_index": player_index,
                "decision_identity": decision_identity,
                "outcome_snapshot_identity": outcome_snapshot_identity,
                "action_outcome_event": action_event,
                "reward_components": (
                    {
                        name: float(values[lobby_index, player_index])
                        for name, values in reward_values.items()
                    }
                    if isinstance(reward_values, Mapping) else None
                ),
                "decision_hash": native["decision_hashes"][env_index],
                "decision_entity_identity": native["decision_entity_identity"][env_index],
                "next_identity": native["next_identities"][env_index],
                "next_hash": native["next_hashes"][env_index],
                "next_entity_identity": native["next_entity_identity"][env_index],
                "action_context": action_context,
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
            # Avoid dispatching Tensor.to() for the common native path: the
            # producer already supplies tensors on the rollout device/dtype.
            if value.device == self.device and value.dtype == dtype:
                return value
            return value.to(device=self.device, dtype=dtype)

        return torch.as_tensor(value, dtype=dtype, device=self.device)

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
                    # A reset/auto-reset row belongs to a new episode even when
                    # the Engine's per-player done bit is false (e.g. lobby reset).
                    next_state_is_valid = (
                        self.trajectory_valid[t + 1]
                        & ~self.episode_starts[t + 1]
                    )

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
            self._compute_strategy_returns_and_advantages(
                next_value, next_done, gamma, gae_lambda, next_state_valid
            )

    def _compute_strategy_returns_and_advantages(
        self, next_value, next_done, gamma, gae_lambda, next_state_valid
    ):
        """Compute segment-level GAE only at strategic decision boundaries.

        A strategic action owns the action/reward interval beginning at its row
        and ending before the next strategic decision, terminal transition,
        invalid row, episode reset, or rollout boundary. Timeline facts are
        transferred to CPU in one compact batch so sparse Python segmentation
        does not synchronize the accelerator once per player/timestep.
        """
        steps = self.ptr
        self.strategy_advantages[:steps].zero_()
        self.strategy_returns[:steps].zero_()
        if steps <= 0 or not self._has_strategic_decisions:
            return

        timeline = torch.cat(
            (
                (self.rewards[:steps] + self.strategy_rewards[:steps]).unsqueeze(-1),
                self.values[:steps].unsqueeze(-1),
                self.dones[:steps].unsqueeze(-1),
                self.trajectory_valid[:steps].to(dtype=torch.float32).unsqueeze(-1),
                self.episode_starts[:steps].to(dtype=torch.float32).unsqueeze(-1),
                self.strategy_decision_valid[:steps].to(dtype=torch.float32).unsqueeze(-1),
            ),
            dim=-1,
        ).detach().cpu().numpy()
        next_rows = torch.stack(
            (
                next_value,
                next_done,
                next_state_valid.to(dtype=torch.float32),
            ),
            dim=-1,
        ).detach().cpu().numpy()

        advantages = np.zeros((steps, self.num_envs), dtype=np.float32)
        returns = np.zeros_like(advantages)
        for agent in range(self.num_envs):
            decisions = np.flatnonzero(
                (timeline[:, agent, 5] > 0.5)
                & (timeline[:, agent, 3] > 0.5)
            ).tolist()
            following_advantage = 0.0

            for decision_position in range(len(decisions) - 1, -1, -1):
                start = decisions[decision_position]
                next_decision = (
                    decisions[decision_position + 1]
                    if decision_position + 1 < len(decisions) else None
                )
                boundary = next_decision if next_decision is not None else steps
                end = boundary - 1
                terminal = False
                valid_end = True

                for step in range(start, boundary):
                    if step > start and timeline[step, agent, 4] > 0.5:
                        end = step - 1
                        valid_end = False
                        break
                    if timeline[step, agent, 3] <= 0.5:
                        end = step - 1
                        valid_end = False
                        break
                    end = step
                    if timeline[step, agent, 2] > 0.5:
                        terminal = True
                        break

                duration = max(1, end - start + 1)
                discounted_reward = sum(
                    (float(gamma) ** offset) * float(timeline[step, agent, 0])
                    for offset, step in enumerate(range(start, end + 1))
                )
                next_decision_starts_episode = (
                    next_decision is not None
                    and timeline[next_decision, agent, 4] > 0.5
                )
                has_next_decision = (
                    next_decision is not None
                    and not next_decision_starts_episode
                    and not terminal
                    and valid_end
                    and end == next_decision - 1
                )
                if terminal or not valid_end:
                    bootstrap = 0.0
                elif has_next_decision:
                    bootstrap = float(timeline[next_decision, agent, 1])
                elif (
                    end == steps - 1
                    and next_rows[agent, 1] <= 0.5
                    and next_rows[agent, 2] > 0.5
                ):
                    bootstrap = float(next_rows[agent, 0])
                else:
                    bootstrap = 0.0

                delta = (
                    discounted_reward
                    + (float(gamma) ** duration) * bootstrap
                    - float(timeline[start, agent, 1])
                )
                if has_next_decision:
                    advantage = (
                        delta
                        + ((float(gamma) * float(gae_lambda)) ** duration)
                        * following_advantage
                    )
                else:
                    advantage = delta
                advantages[start, agent] = advantage
                returns[start, agent] = advantage + float(timeline[start, agent, 1])
                following_advantage = advantage

                if terminal or not valid_end or next_decision_starts_episode:
                    following_advantage = 0.0

        self.strategy_advantages[:steps].copy_(
            torch.as_tensor(advantages, dtype=torch.float32, device=self.device)
        )
        self.strategy_returns[:steps].copy_(
            torch.as_tensor(returns, dtype=torch.float32, device=self.device)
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

        strategic_valid = self.strategy_decision_valid[:self.ptr]
        if strategic_valid.any():
            strategic_advantages = self.strategy_advantages[:self.ptr][strategic_valid]
            strategic_mean = strategic_advantages.mean()
            strategic_std = strategic_advantages.std(unbiased=False)
            # Sparse heads often have only one decision in a rollout. Keep its
            # absolute credit instead of normalizing a singleton to zero.
            if strategic_advantages.numel() > 1 and bool(strategic_std > eps):
                self.strategy_advantages[:self.ptr][strategic_valid] = (
                    strategic_advantages - strategic_mean
                ) / (strategic_std + eps)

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
                "composition_candidate_features": self.composition_candidate_features[:steps].reshape(
                    total_transitions, 32, 16
                )[batch_idx],
                "composition_candidate_mask": self.composition_candidate_mask[:steps].reshape(
                    total_transitions, 32
                )[batch_idx],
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
                "strategy_actions": self.strategy_actions[:steps].reshape(total_transitions)[batch_idx],
                "strategy_logprobs": self.strategy_logprobs[:steps].reshape(total_transitions)[batch_idx],
                "strategy_logits": self.strategy_logits[:steps].reshape(
                    total_transitions, len(STRATEGY_CHOICES)
                )[batch_idx],
                "strategy_probabilities": self.strategy_probabilities[:steps].reshape(
                    total_transitions, len(STRATEGY_CHOICES)
                )[batch_idx],
                "strategy_masks": self.strategy_masks[:steps].reshape(
                    total_transitions, len(STRATEGY_CHOICES)
                )[batch_idx],
                "strategy_context": self.strategy_context[:steps].reshape(
                    total_transitions, 2
                )[batch_idx],
                "strategy_novelty": self.strategy_novelty[:steps].reshape(total_transitions)[batch_idx],
                "strategy_boundary_reason": self.strategy_boundary_reason[:steps].reshape(total_transitions)[batch_idx],
                "strategy_decision_valid": self.strategy_decision_valid[:steps].reshape(total_transitions)[batch_idx],
                "composition_actions": self.composition_actions[:steps].reshape(total_transitions)[batch_idx],
                "composition_logprobs": self.composition_logprobs[:steps].reshape(total_transitions)[batch_idx],
                "composition_logits": self.composition_logits[:steps].reshape(total_transitions, 32)[batch_idx],
                "composition_probabilities": self.composition_probabilities[:steps].reshape(total_transitions, 32)[batch_idx],
                "composition_decision_valid": self.composition_decision_valid[:steps].reshape(total_transitions)[batch_idx],
                "active_composition_features": self.active_composition_features[:steps].reshape(total_transitions, 16)[batch_idx],
                "target_level_actions": self.target_level_actions[:steps].reshape(total_transitions)[batch_idx],
                "target_level_logprobs": self.target_level_logprobs[:steps].reshape(total_transitions)[batch_idx],
                "target_level_logits": self.target_level_logits[:steps].reshape(total_transitions, 10)[batch_idx],
                "target_level_probabilities": self.target_level_probabilities[:steps].reshape(total_transitions, 10)[batch_idx],
                "target_level_masks": self.target_level_masks[:steps].reshape(total_transitions, 10)[batch_idx],
                "target_level_decision_valid": self.target_level_decision_valid[:steps].reshape(total_transitions)[batch_idx],
                "active_target_levels": self.active_target_levels[:steps].reshape(total_transitions)[batch_idx],
                "active_strategies": self.active_strategies[:steps].reshape(total_transitions)[batch_idx],
                "previous_strategies": self.previous_strategies[:steps].reshape(total_transitions)[batch_idx],
                "composition_plan_identities": [
                    self.composition_plan_identities[index // self.num_envs][index % self.num_envs]
                    for index in batch_idx.detach().cpu().tolist()
                ],
                "composition_plan_versions": self.composition_plan_versions[:steps].reshape(total_transitions)[batch_idx],
                "target_levels": self.target_levels[:steps].reshape(total_transitions)[batch_idx],
                "plan_transition": self.plan_transition[:steps].reshape(total_transitions)[batch_idx],
                "strategy_transition": self.strategy_transition[:steps].reshape(total_transitions)[batch_idx],
                "strategy_advantages": self.strategy_advantages[:steps].reshape(total_transitions)[batch_idx],
                "strategy_returns": self.strategy_returns[:steps].reshape(total_transitions)[batch_idx],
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

        # Cache flattened views for the lifetime of this generator. The source
        # buffers are time-major and contiguous, so flattening their first two
        # dimensions is a view; each minibatch then performs one linear gather
        # per carrier instead of a two-dimensional advanced-index operation.
        flat_source_cache = {}

        def sequence_tensor(source, flat_indices, output_length, batch_agents):
            source_key = id(source)
            flat_source = flat_source_cache.get(source_key)
            if flat_source is None:
                flat_source = source[:steps].reshape(
                    steps * self.num_envs, *source.shape[2:]
                )
                flat_source_cache[source_key] = flat_source
            gathered = flat_source.index_select(0, flat_indices)
            return gathered.reshape(
                output_length, batch_agents, *source.shape[2:]
            )

        for length, all_agents, all_starts in descriptors:
            chunk_count = all_agents.numel()
            order = torch.randperm(chunk_count, device=self.device)
            chunks_per_batch = max(1, batch_size // length)
            time_offsets = torch.arange(length, device=self.device).unsqueeze(1)
            for offset in range(0, chunk_count, chunks_per_batch):
                selected = order[offset:offset + chunks_per_batch]
                agents = all_agents.index_select(0, selected)
                starts = all_starts.index_select(0, selected)
                agent_indices = agents.unsqueeze(0).expand(length, -1)
                flat_indices = (
                    (starts.unsqueeze(0) + time_offsets) * self.num_envs
                    + agent_indices
                ).reshape(-1)
                recurrent_indices = starts * self.num_envs + agents
                identity_locators = torch.stack((starts, agents), dim=1).detach().cpu().tolist()

                def gather(source):
                    return sequence_tensor(
                        source, flat_indices, length, agents.numel()
                    )

                semantic_numeric = gather(self.semantic_numeric)
                trait_ids = gather(self.semantic_trait_ids)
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
                    "champion_ids": gather(self.semantic_champion_ids),
                    "composition_candidate_features": gather(self.composition_candidate_features),
                    "composition_candidate_mask": gather(self.composition_candidate_mask),
                    "items": {
                        name: value.reshape(length, agents.numel(), *value.shape[1:])
                        for name, value in semantic_items.items()
                        if isinstance(value, torch.Tensor) and value.ndim > 0
                    },
                }
                packed = gather(self._mask_buffer)
                masks = {
                    name: packed[..., mask_offset:mask_offset + width].view(
                        length, agents.numel(), *self._mask_shapes[name]
                    )
                    for name, (mask_offset, width) in self._mask_offsets.items()
                }
                yield {
                    "obs": gather(self.obs),
                    "actions": gather(self.actions),
                    "logprobs": gather(self.logprobs),
                    "advantages": gather(self.advantages),
                    "returns": gather(self.returns),
                    "values": gather(self.values),
                    "recurrent_state": sequence_tensor(
                        self.recurrent_states, recurrent_indices, 1, agents.numel()
                    ).squeeze(0),
                    # Preserve source player identity after chunk selection/shuffling.
                    "agent_indices": agents,
                    "episode_start": gather(self.episode_starts),
                    "loss_mask": gather(self.optimization_valid),
                    "strategy_actions": gather(self.strategy_actions),
                    "strategy_logprobs": gather(self.strategy_logprobs),
                    "strategy_logits": gather(self.strategy_logits),
                    "strategy_probabilities": gather(self.strategy_probabilities),
                    "strategy_masks": gather(self.strategy_masks),
                    "strategy_context": gather(self.strategy_context),
                    "strategy_novelty": gather(self.strategy_novelty),
                    "strategy_boundary_reason": gather(self.strategy_boundary_reason),
                    "strategy_decision_valid": gather(self.strategy_decision_valid),
                    "composition_actions": gather(self.composition_actions),
                    "composition_logprobs": gather(self.composition_logprobs),
                    "composition_logits": gather(self.composition_logits),
                    "composition_probabilities": gather(self.composition_probabilities),
                    "composition_decision_valid": gather(self.composition_decision_valid),
                    "active_composition_features": gather(self.active_composition_features),
                    "target_level_actions": gather(self.target_level_actions),
                    "target_level_logprobs": gather(self.target_level_logprobs),
                    "target_level_logits": gather(self.target_level_logits),
                    "target_level_probabilities": gather(self.target_level_probabilities),
                    "target_level_masks": gather(self.target_level_masks),
                    "target_level_decision_valid": gather(self.target_level_decision_valid),
                    "active_target_levels": gather(self.active_target_levels),
                    "active_strategies": gather(self.active_strategies),
                    "previous_strategies": gather(self.previous_strategies),
                    "composition_plan_identities": [
                        [
                            self.composition_plan_identities[start_value + time_index][agent_value]
                            for start_value, agent_value in identity_locators
                        ]
                        for time_index in range(length)
                    ],
                    "composition_plan_versions": gather(self.composition_plan_versions),
                    "target_levels": gather(self.target_levels),
                    "plan_transition": gather(self.plan_transition),
                    "strategy_transition": gather(self.strategy_transition),
                    "strategy_advantages": gather(self.strategy_advantages),
                    "strategy_returns": gather(self.strategy_returns),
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
        self._strategy_source_indices.clear()
        self._latest_strategy_source_indices = [None for _ in range(self.num_envs)]
        self._recurrent_chunk_cache.clear()
        self._hierarchical_metadata_present = None
        self._has_strategic_decisions = False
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
            "strategic_decision_count": int(self.strategy_decision_valid[:self.ptr].sum().item()),
            "strategy_transition_count": int(self.strategy_transition[:self.ptr].sum().item()),
            "plan_transition_count": int(self.plan_transition[:self.ptr].sum().item()),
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