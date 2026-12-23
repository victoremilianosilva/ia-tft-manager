"""Typed, zero-copy boundary between NativeDecisionBatch and the PPO policy.

The Engine owns factual projection and packed legality. The semantic carrier
contains the raw native evidence used by strategic evaluators (economy, board,
bench, shop, items, composition ownership, direction/pivot, priorities,
opportunity costs and lineup state); evaluator recommendations and selected
actions are deliberately not part of the policy input. This is not a teacher-label
or action-imitation path: the PPO receives factual evidence and must infer its
own action values. Decision identities and rollout outcome contexts remain provenance
sidecars and are not forwarded as evaluator recommendations to the policy. This
adapter performs only shape-preserving tensor views/transfers; it never reconstructs player
state, identities, events, or action legality.
"""
from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Mapping, Sequence

import numpy as np
import torch

from action_contract import (
    ACTION_CONTRACT_HASH,
    ACTION_CONTRACT_ID,
    ACTION_CONTRACT_VERSION,
    MASK_CONTRACT_HASH,
    MASK_CONTRACT_ID,
    MASK_CONTRACT_VERSION,
    MASK_SHAPES,
)
from cpp_lobby_env import CppTFTLobbyWrapper
from engine_contracts import PLAYERS_PER_LOBBY
MAX_COMPOSITION_CANDIDATES = 32
COMPOSITION_CANDIDATE_FEATURES = 16

# Immutable v9 item layout metadata is shared by every adapter invocation.
# Keep this ordered exactly like the native packed semantic numeric carrier.
_ITEM_BLOCK_LAYOUTS = (
    ("components", (10,)),
    ("inventory", (9, 17)),
    ("recipes", (100, 17)),
    ("inventory_target_fit", (9, 37)),
    ("recipe_target_fit", (100, 37)),
    ("anvil_state", (3,)),
    ("anvil_options", (9, 11)),
)
_ITEM_BLOCK_LAYOUTS = tuple(
    (
        name,
        inner_shape,
        int(np.prod(inner_shape, dtype=np.int64)),
        tuple(
            np.dtype(np.float32).itemsize
            * int(np.prod(inner_shape[index + 1 :], dtype=np.int64))
            for index in range(len(inner_shape))
        ),
    )
    for name, inner_shape in _ITEM_BLOCK_LAYOUTS
)
_ITEM_BLOCK_NAMES = tuple(layout[0] for layout in _ITEM_BLOCK_LAYOUTS)

from semantic_observation import (
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ITEM_OFFSET,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_TRAIT_SLOTS,
)


class _NativeIndexedRows(Sequence):
    """Python Sequence facade over a C++ owner that materializes rows on demand."""

    __slots__ = ("_owner",)

    def __init__(self, owner):
        if not hasattr(owner, "__len__") or not hasattr(owner, "__getitem__"):
            raise TypeError("Native semantic rows must expose indexed access.")
        self._owner = owner

    def __len__(self):
        return len(self._owner)

    def __getitem__(self, index):
        return self._owner[index]


class PackedActionMaskViews(Mapping):
    """Lazy Mapping over the single native packed mask tensor.

    The policy keeps its named-mask interface, but the production adapter no
    longer allocates a second dictionary containing twelve tensor views for
    every decision. Each requested mask is a view into the same packed owner.
    """

    __slots__ = ("_packed", "_batch_size", "_views")

    _offsets = {}
    _indices = {}
    _cursor = 0
    for _index, (_name, _shape) in enumerate(MASK_SHAPES.items()):
        _width = int(np.prod(_shape))
        _offsets[_name] = (_cursor, _cursor + _width, tuple(_shape))
        _indices[_name] = _index
        _cursor += _width
    _packed_width = _cursor
    del _index, _name, _shape, _width, _cursor

    def __init__(self, packed: torch.Tensor):
        if not isinstance(packed, torch.Tensor) or packed.dtype != torch.bool or packed.ndim != 2:
            raise TypeError("Packed native masks must be a bool [agent, mask-width] tensor.")
        if packed.shape[1] != self._packed_width:
            raise ValueError("Packed native mask width does not match the action contract.")
        self._packed = packed
        self._batch_size = int(packed.shape[0])
        self._views = [None] * len(self._offsets)

    @property
    def packed_tensor(self):
        """Borrow the contiguous carrier for direct Rollout ingestion."""
        return self._packed

    @property
    def packed_shapes(self):
        """Ordered field layout matching the packed native carrier."""
        return tuple((name, tuple(shape)) for name, shape in MASK_SHAPES.items())

    def __getitem__(self, name):
        try:
            start, end, shape = self._offsets[name]
            index = self._indices[name]
        except KeyError:
            raise KeyError(name) from None
        view = self._views[index]
        if view is None:
            view = self._packed[:, start:end].view(self._batch_size, *shape)
            self._views[index] = view
        return view

    def __iter__(self):
        return iter(MASK_SHAPES)

    def __len__(self):
        return len(MASK_SHAPES)


@dataclass(frozen=True)
class NativePPOInputBatch:
    """One aligned policy batch backed by native contiguous carriers."""

    observations: torch.Tensor
    masks: Mapping[str, torch.Tensor]
    semantic_state: Mapping[str, object]
    identities: Sequence[Mapping]
    hashes: Sequence[str]
    entity_identity: Sequence[Mapping]
    contract_id: str
    contract_hash: str
    decision_identities: object = ()
    rollout_action_contexts: object = ()

    @classmethod
    def from_native_payload(cls, payload, device):
        if not isinstance(payload, Mapping):
            raise TypeError("Native PPO payload must be a mapping.")
        if (
            payload.get("contract_id") != "tft.native-ppo-input"
            or payload.get("contract_version") != 2
        ):
            raise ValueError("Unsupported native PPO input contract.")
        base = cls.from_projection(
            payload.get("observations"),
            payload.get("action_masks"),
            payload.get("semantic_projection"),
            device,
        )
        decision_identities = payload.get("decision_identities", ())
        rollout_action_contexts = payload.get("rollout_action_contexts", ())
        lobby_count = base.observations.shape[0] // PLAYERS_PER_LOBBY
        if (
            isinstance(decision_identities, (str, bytes))
            or not hasattr(decision_identities, "__len__")
            or not hasattr(decision_identities, "__getitem__")
            or len(decision_identities) != lobby_count
        ):
            raise TypeError(
                "Native PPO decision identities must be an indexed carrier with one row per lobby."
            )
        payload_kind = payload.get("kind")
        if payload_kind not in ("reset", "step"):
            raise ValueError("Native PPO payload kind must be reset or step.")
        expected_action_context_rows = lobby_count if payload_kind == "step" else 0
        if (
            isinstance(rollout_action_contexts, (str, bytes))
            or not hasattr(rollout_action_contexts, "__len__")
            or not hasattr(rollout_action_contexts, "__getitem__")
            or len(rollout_action_contexts) != expected_action_context_rows
        ):
            raise TypeError(
                "Native PPO rollout action contexts must match the payload transition kind."
            )
        if rollout_action_contexts:
            # NativeRolloutActionContextBatch is the production carrier. Never
            # index it here: __getitem__ is an explicit cold-path dict adapter.
            native_validator = getattr(rollout_action_contexts, "validate_for_rollout", None)
            if not callable(native_validator):
                raise TypeError("PPO rollout provenance must remain in its native event carrier.")
            native_validator()
        semantic_state = base.semantic_state
        return cls(
            observations=base.observations,
            masks=base.masks,
            semantic_state=semantic_state,
            identities=base.identities,
            hashes=base.hashes,
            entity_identity=base.entity_identity,
            contract_id=base.contract_id,
            contract_hash=base.contract_hash,
            decision_identities=decision_identities,
            rollout_action_contexts=rollout_action_contexts,
        )

    @classmethod
    def from_projection(cls, observations, packed_masks, projection, device):
        if not isinstance(projection, Mapping):
            raise TypeError("Native PPO projection must be a mapping.")
        if isinstance(observations, torch.Tensor):
            if observations.dtype != torch.float32 or observations.ndim != 2:
                raise ValueError("PPO observation tensor must be float32 [agent, feature].")
            if not observations.is_contiguous():
                raise ValueError("PPO observation tensor must be contiguous.")
            agent_count = observations.shape[0]
            if agent_count % PLAYERS_PER_LOBBY:
                raise ValueError("PPO observation rows must form complete eight-player lobbies.")
            lobby_count = agent_count // PLAYERS_PER_LOBBY
            obs_dim = observations.shape[-1]
            observation_rows = observations
            observation_tensor = observations.to(device=device)
        else:
            if not isinstance(observations, np.ndarray):
                raise TypeError("Native observations must be a NumPy carrier or torch tensor.")
            if observations.dtype != np.float32 or observations.ndim != 3:
                raise ValueError("Native observations must be float32 [lobby, player, feature].")
            if observations.shape[1] != PLAYERS_PER_LOBBY:
                raise ValueError("Native observation player axis must contain exactly eight rows.")
            if not observations.flags.c_contiguous:
                raise ValueError("Native observations must be contiguous.")
            lobby_count = observations.shape[0]
            agent_count = lobby_count * PLAYERS_PER_LOBBY
            obs_dim = observations.shape[-1]
            observation_rows = observations.reshape(agent_count, obs_dim)
            # Native observation carriers may be immutable. Torch does not
            # support read-only NumPy-backed tensors, so copy only that tiny
            # scalar observation carrier; writable buffers retain zero-copy.
            if not observation_rows.flags.writeable:
                observation_rows = np.array(
                    observation_rows, dtype=np.float32, order="C", copy=True
                )
            observation_tensor = torch.as_tensor(
                observation_rows, dtype=torch.float32, device=device
            )

        if not isinstance(packed_masks, np.ndarray):
            raise TypeError("Native action masks must be one packed NumPy carrier.")
        expected_masks = (
            lobby_count,
            PLAYERS_PER_LOBBY,
            CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH,
        )
        if (
            packed_masks.dtype != np.bool_
            or packed_masks.shape != expected_masks
            or not packed_masks.flags.c_contiguous
        ):
            raise ValueError(
                "Native action masks must be contiguous bool "
                f"{expected_masks}; received {packed_masks.dtype} {packed_masks.shape}."
            )

        numeric = np.asarray(projection.get("numeric"))
        champion_ids = np.asarray(projection.get("champion_ids"))
        trait_ids = np.asarray(projection.get("trait_ids"))
        item_blocks = projection.get("item_blocks")
        if (
            not isinstance(item_blocks, Mapping)
            or len(item_blocks) != len(_ITEM_BLOCK_NAMES)
            or any(name not in item_blocks for name in _ITEM_BLOCK_NAMES)
        ):
            raise ValueError("Native semantic item block views are incomplete.")
        if numeric.dtype != np.float32 or numeric.shape != (lobby_count, PLAYERS_PER_LOBBY, SEMANTIC_NUMERIC_DIM):
            raise ValueError("Native semantic item blocks require the canonical float32 v9 carrier.")
        for name, inner_shape, _width, expected_inner_strides in _ITEM_BLOCK_LAYOUTS:
            expected_shape = (lobby_count, PLAYERS_PER_LOBBY, *inner_shape)
            block = np.asarray(item_blocks[name])
            flattened = block.reshape((lobby_count * PLAYERS_PER_LOBBY,) + inner_shape) if block.shape == expected_shape else None
            if (
                block.dtype != np.float32
                or block.shape != expected_shape
                or block.flags.writeable
                or not np.shares_memory(block, numeric)
                or block.strides[:2] != numeric.strides[:2]
                or block.strides[2:] != expected_inner_strides
                or flattened is None
                or not np.shares_memory(flattened, numeric)
            ):
                raise ValueError(
                    f"Native semantic item block {name!r} must be a readonly strided view over the v9 carrier."
                )
        expected_numeric = (agent_count, SEMANTIC_NUMERIC_DIM)
        expected_champions = (agent_count, SEMANTIC_ENTITY_SLOTS)
        expected_traits = (agent_count, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS)
        if numeric.shape == (lobby_count, PLAYERS_PER_LOBBY, SEMANTIC_NUMERIC_DIM):
            numeric = numeric.reshape(expected_numeric)
        if champion_ids.shape == (lobby_count, PLAYERS_PER_LOBBY, SEMANTIC_ENTITY_SLOTS):
            champion_ids = champion_ids.reshape(expected_champions)
        if trait_ids.shape == (lobby_count, PLAYERS_PER_LOBBY, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS):
            trait_ids = trait_ids.reshape(expected_traits)
        for name, value, dtype, shape in (
            ("numeric", numeric, np.float32, expected_numeric),
            ("champion_ids", champion_ids, np.int64, expected_champions),
            ("trait_ids", trait_ids, np.int64, expected_traits),
        ):
            if value.dtype != dtype or value.shape != shape or not value.flags.c_contiguous:
                raise ValueError(
                    f"Native semantic {name} must be contiguous {dtype} {shape}; "
                    f"received {value.dtype} {value.shape}."
                )

        identities = projection.get("identities")
        hashes = projection.get("hashes")
        entity_identity = projection.get("entity_identity")
        for name, values in (
            ("identities", identities),
            ("hashes", hashes),
            ("entity_identity", entity_identity),
        ):
            if (
                isinstance(values, (str, bytes))
                or not hasattr(values, "__len__")
                or not hasattr(values, "__getitem__")
                or len(values) != agent_count
            ):
                raise ValueError(f"Native semantic {name} must contain one indexed row per player.")
            if not isinstance(values, Sequence):
                values = _NativeIndexedRows(values)
                if name == "identities":
                    identities = values
                elif name == "entity_identity":
                    entity_identity = values
                else:
                    hashes = values
        composition_candidates = projection.get("composition_candidates")
        # Missing sidecars remain unavailable; they are never converted into
        # observed empty sets or fabricated numeric values.
        if composition_candidates is None:
            flattened_candidates = [None for _ in range(agent_count)]
        else:
            if (
                isinstance(composition_candidates, (str, bytes))
                or not hasattr(composition_candidates, "__len__")
                or len(composition_candidates) != lobby_count
            ):
                raise ValueError(
                    "Native composition candidate sidecar must contain one indexed row per lobby."
                )
            flattened_candidates = []
            for lobby_index in range(lobby_count):
                lobby_rows = composition_candidates[lobby_index]
                if (
                    isinstance(lobby_rows, (str, bytes))
                    or not hasattr(lobby_rows, "__len__")
                    or len(lobby_rows) != PLAYERS_PER_LOBBY
                ):
                    raise ValueError(
                        "Native composition candidates must contain eight player rows."
                    )
                for player_index in range(PLAYERS_PER_LOBBY):
                    candidate_set = lobby_rows[player_index]
                    identity = identities[lobby_index * PLAYERS_PER_LOBBY + player_index]
                    if candidate_set is None:
                        flattened_candidates.append(None)
                        continue
                    if not isinstance(candidate_set, Mapping):
                        raise TypeError(
                            "Native composition candidate set must be a mapping or None."
                        )
                    provenance = identity.get("strategic_owner_provenance")
                    expected_source_sequence = (
                        provenance.get("strategic_context_sequence")
                        if isinstance(provenance, Mapping) else None
                    )
                    if (
                        isinstance(expected_source_sequence, bool)
                        or not isinstance(expected_source_sequence, int)
                        or expected_source_sequence <= 0
                    ):
                        expected_source_sequence = None
                    if (
                        candidate_set.get("schema_version") != 1
                        or candidate_set.get("match_id") != identity.get("episode_id")
                        or candidate_set.get("player_id") != identity.get("player_id")
                        or candidate_set.get("round") != identity.get("round")
                        or expected_source_sequence is None
                        or candidate_set.get("source_sequence") != expected_source_sequence
                        or candidate_set.get("valid") is not True
                        or not isinstance(candidate_set.get("options"), list)
                    ):
                        raise ValueError(
                            "Native composition candidate set identity, freshness, or schema is invalid."
                        )
                    seen_candidate_identities = set()
                    for option in candidate_set["options"]:
                        if (
                            not isinstance(option, Mapping)
                            or not option.get("composition_identity")
                            or not option.get("direction")
                            or not isinstance(option.get("candidate_unit_ids"), list)
                            or not option["candidate_unit_ids"]
                        ):
                            raise ValueError(
                                "Native composition candidate option is incomplete."
                            )
                        identity_key = option["composition_identity"]
                        if identity_key in seen_candidate_identities:
                            raise ValueError("Native composition candidate identities must be unique.")
                        seen_candidate_identities.add(identity_key)
                        for numeric_field in (
                            "anchor_value", "transition_cost", "contestation"
                        ):
                            value = option.get(numeric_field)
                            if (
                                isinstance(value, bool)
                                or not isinstance(value, (int, float))
                                or not np.isfinite(value)
                            ):
                                raise ValueError(
                                    f"Native composition candidate {numeric_field} must be finite."
                                )
                    flattened_candidates.append(candidate_set)

        composition_feature_rows = np.zeros(
            (agent_count, MAX_COMPOSITION_CANDIDATES, COMPOSITION_CANDIDATE_FEATURES),
            dtype=np.float32,
        )
        composition_candidate_mask = np.zeros(
            (agent_count, MAX_COMPOSITION_CANDIDATES), dtype=np.bool_
        )
        composition_candidate_identities = [
            [None for _ in range(MAX_COMPOSITION_CANDIDATES)]
            for _ in range(agent_count)
        ]
        for agent_index, candidate_set in enumerate(flattened_candidates):
            if candidate_set is None:
                continue
            options = candidate_set["options"]
            if len(options) > MAX_COMPOSITION_CANDIDATES:
                raise ValueError(
                    "Native composition candidate count exceeds the explicit PPO sidecar capacity."
                )
            for option_index, option in enumerate(options):
                unit = option.get("anchor_unit")
                unit = unit if isinstance(unit, Mapping) else {}
                raw_features = (
                    option.get("anchor_value", 0.0) / 50.0,
                    option.get("transition_cost", 0.0),
                    option.get("contestation", 0.0) / 21.0,
                    option.get("reusable_owned_units", 0) / 10.0,
                    float(bool(option.get("shop_available", False))),
                    unit.get("cost", 0) / 5.0,
                    unit.get("star", 1) / 3.0,
                    unit.get("copies_owned", 0) / 9.0,
                    float(bool(unit.get("on_board", False))),
                    float(bool(unit.get("on_bench", False))),
                    float(bool(unit.get("is_core", False))),
                    unit.get("board_contribution", 0.0),
                    unit.get("composition_fit", 0.0),
                    unit.get("item_fit", 0.0),
                    float(bool(unit.get("item_fit_available", False))),
                    unit.get("item_fit_uncertainty", 1.0),
                )
                feature_values = np.asarray(raw_features, dtype=np.float32)
                if not np.isfinite(feature_values).all():
                    raise ValueError("Native composition candidate features must be finite.")
                composition_feature_rows[agent_index, option_index] = feature_values
                composition_candidate_mask[agent_index, option_index] = True
                composition_candidate_identities[agent_index][option_index] = (
                    option["composition_identity"]
                )

        contract_id = projection.get("contract_id")
        contract_hash = projection.get("contract_hash")
        if contract_id != "tft.ppo.semantic-native-state.v9":
            raise ValueError("Native PPO requires semantic-state v9.")
        if not isinstance(contract_hash, str) or len(contract_hash) != 64:
            raise ValueError("Native semantic contract hash is missing or invalid.")

        mask_rows = packed_masks.reshape(
            agent_count, CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH
        )
        packed_tensor = torch.as_tensor(mask_rows, dtype=torch.bool, device=device)
        if PackedActionMaskViews._packed_width != CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH:
            raise RuntimeError("Python and native packed action-mask layouts diverge.")
        masks = PackedActionMaskViews(packed_tensor)

        numeric_tensor = torch.as_tensor(numeric, dtype=torch.float32, device=device)
        champion_tensor = torch.as_tensor(champion_ids, dtype=torch.long, device=device)
        trait_tensor = torch.as_tensor(trait_ids, dtype=torch.long, device=device)
        # The native blocks above are validated as immutable v9 views over
        # this carrier. Transfer the aggregate numeric buffer only once, then
        # expose the same regions as Torch views; moving each block separately
        # would duplicate host-to-device traffic and storage.
        native_item_views = {}
        item_offset = SEMANTIC_ITEM_OFFSET
        for name, inner_shape, width, _expected_inner_strides in _ITEM_BLOCK_LAYOUTS:
            native_item_views[name] = numeric_tensor[
                :, item_offset:item_offset + width
            ].view((agent_count,) + inner_shape)
            item_offset += width
        if item_offset != SEMANTIC_NUMERIC_DIM:
            raise RuntimeError("Native semantic item blocks do not cover the v9 item region.")
        anvil_state = native_item_views["anvil_state"]
        item_state = {
            "trait_ids": trait_tensor,
            "components": native_item_views["components"],
            "inventory": native_item_views["inventory"],
            "recipes": native_item_views["recipes"],
            "inventory_target_fit": native_item_views["inventory_target_fit"],
            "recipe_target_fit": native_item_views["recipe_target_fit"],
            "anvil_pending": anvil_state[:, 0] > 0.5,
            "anvil_kind_features": anvil_state[:, 1:3],
            "anvil_options": native_item_views["anvil_options"],
        }
        semantic_state = {
            "numeric": numeric_tensor,
            "items": item_state,
            "champion_ids": champion_tensor,
            "entity_identity": entity_identity,
            "composition_candidates": flattened_candidates,
            "composition_candidate_features": torch.as_tensor(
                composition_feature_rows, dtype=torch.float32, device=device
            ),
            "composition_candidate_mask": torch.as_tensor(
                composition_candidate_mask, dtype=torch.bool, device=device
            ),
            "composition_candidate_identities": composition_candidate_identities,
            "identities": identities,
            "hashes": hashes,
            "contract_id": contract_id,
            "contract_hash": contract_hash,
        }
        return cls(
            observations=observation_tensor,
            masks=masks,
            semantic_state=semantic_state,
            identities=identities,
            hashes=hashes,
            entity_identity=entity_identity,
            contract_id=contract_id,
            contract_hash=contract_hash,
        )



def build_native_rollout_transition_metadata(
    decision_input: NativePPOInputBatch,
    next_input: NativePPOInputBatch,
    *,
    reward_components: Mapping[str, np.ndarray] | None = None,
) -> dict:
    """Pair one decision carrier with the native StepResult and next-state carriers."""
    if not isinstance(decision_input, NativePPOInputBatch) or not isinstance(
        next_input, NativePPOInputBatch
    ):
        raise TypeError("Native rollout metadata requires two NativePPOInputBatch values.")
    if (
        decision_input.contract_id != next_input.contract_id
        or decision_input.contract_hash != next_input.contract_hash
        or decision_input.contract_id != "tft.ppo.semantic-native-state.v9"
    ):
        raise ValueError("Native rollout decision and next-state contracts must match.")
    lobby_count = len(next_input.decision_identities)
    rollout_action_contexts = next_input.rollout_action_contexts
    if lobby_count <= 0 or len(rollout_action_contexts) != lobby_count:
        raise ValueError("Native StepResult must provide one compact action context per lobby.")
    if len(decision_input.identities) != len(next_input.identities):
        raise ValueError("Native rollout decision and next-state player rows must align.")
    retained_rewards = None
    if reward_components is not None:
        if not isinstance(reward_components, Mapping):
            raise TypeError("Native rollout reward components must be a mapping.")
        expected_reward_shape = (lobby_count, PLAYERS_PER_LOBBY)
        required_reward_fields = ("total", "action", "combat", "placement")
        # Copy only the four tiny [lobby, player] scalar reward carriers into one
        # compact owner. Keeping a NumPy view of the native batch could otherwise
        # pin its much larger auto-reset semantic snapshot for the whole rollout.
        packed_rewards = np.empty(
            (len(required_reward_fields), *expected_reward_shape), dtype=np.float32
        )
        for component_index, name in enumerate(required_reward_fields):
            values = reward_components.get(name)
            if (
                not isinstance(values, np.ndarray)
                or values.dtype != np.float32
                or values.shape != expected_reward_shape
                or not values.flags.c_contiguous
            ):
                raise ValueError(
                    f"Native rollout reward component {name!r} must be contiguous float32 "
                    f"{expected_reward_shape}."
                )
            if not np.isfinite(values).all():
                raise ValueError(f"Native rollout reward component {name!r} contains non-finite values.")
            np.copyto(packed_rewards[component_index], values)
        retained_rewards = {
            name: packed_rewards[index]
            for index, name in enumerate(required_reward_fields)
        }
        if not np.allclose(
            retained_rewards["total"],
            retained_rewards["action"] + retained_rewards["combat"] + retained_rewards["placement"],
            rtol=0.0, atol=1e-5,
        ):
            raise ValueError("Native rollout reward total diverges from action + combat + placement.")

    metadata = {
        "contract_id": "tft.native-rollout-transition",
        "contract_version": 4 if retained_rewards is not None else 3,
        "decision_identities": decision_input.identities,
        "decision_hashes": decision_input.hashes,
        "decision_entity_identity": decision_input.entity_identity,
        "decision_contract_id": decision_input.contract_id,
        "decision_contract_hash": decision_input.contract_hash,
        "action_contexts": rollout_action_contexts,
        "next_identities": next_input.identities,
        "next_hashes": next_input.hashes,
        "next_entity_identity": next_input.entity_identity,
        "next_contract_id": next_input.contract_id,
        "next_contract_hash": next_input.contract_hash,
        "next_context_identities": next_input.decision_identities,
        "action_contract_id": ACTION_CONTRACT_ID,
        "action_contract_version": ACTION_CONTRACT_VERSION,
        "action_contract_hash": ACTION_CONTRACT_HASH,
        "mask_contract_id": MASK_CONTRACT_ID,
        "mask_contract_version": MASK_CONTRACT_VERSION,
        "mask_contract_hash": MASK_CONTRACT_HASH,
    }
    if retained_rewards is not None:
        metadata.update({
            "reward_contract_id": "tft.ppo.native-reward-components",
            "reward_contract_version": 1,
            "reward_components_validated": True,
            "reward_components": retained_rewards,
        })
    return metadata
