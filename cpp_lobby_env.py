"""Thin Gym-style adapter for the native C++ eight-player lobby.

The wrapper intentionally contains no game rules. The C++ lobby owns the
match state, the eight player environments, action execution, combat,
rewards, the neutral observation carrier and masks. The observation array is
only a [players, 1] batch/device carrier; PPO decision features must be built
from the correlated native semantic-state v9 projection. Python keeps only the
interface expected by LobbyVectorEnv/Trainer.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
import copy
import json
import os
import sys

import numpy as np

from engine_contracts import PLAYERS_PER_LOBBY

from decision_identity import build_player_identity_envelopes
from immutable_snapshot import FrozenDict, FrozenList, freeze_snapshot

_REPO_ROOT = Path(__file__).resolve().parent
# CMake builds may live at the repository root (build/) or under cpp/.
# The extension can be emitted directly in the build directory or in bin/
# (and, on multi-config generators such as Visual Studio, bin/Release).
_CPP_BUILD_DIRS = (
    _REPO_ROOT / "build" / "bin" / "Release",
    _REPO_ROOT / "build" / "bin",
    _REPO_ROOT / "build",
    _REPO_ROOT / "cpp" / "build" / "bin" / "Release",
    _REPO_ROOT / "cpp" / "build" / "bin",
    _REPO_ROOT / "cpp" / "build",
)
# Preserve the priority order above: insert() prepends to sys.path.
for _build_dir in reversed(_CPP_BUILD_DIRS):
    if _build_dir.is_dir() and str(_build_dir) not in sys.path:
        sys.path.insert(0, str(_build_dir))

try:
    import tft_engine as _native_engine
    _NativeTFTLobby = _native_engine.TFTLobby
    _NativeLobbyBatchManager = _native_engine.LobbyBatchManager
    _NativeSemanticCatalog = _native_engine.NativeSemanticCatalog
    # Older native binaries remain importable for read-only audit tooling, but
    # Trainer refuses to start unless the exact PPO strategy catalog is present.
    PPO_STRATEGY_CONTRACT_ID = getattr(_native_engine, "PPO_STRATEGY_CONTRACT_ID", None)
    PPO_STRATEGY_CHOICES = getattr(_native_engine, "PPO_STRATEGY_CHOICES", ())
except ImportError as exc:
    raise ImportError(
        "Não foi possível importar tft_engine. "
        "Compile o módulo C++ com CMake antes de iniciar o Trainer."
    ) from exc


class _NativeFrozenDict(FrozenDict):
    """Shallow, recursively read-only view over one native-owned record."""

    def __init__(self, values=()):
        dict.__init__(self)
        self._view_cache = {}
        source = values.items() if isinstance(values, Mapping) else values
        for key, value in source:
            dict.__setitem__(self, key, value)

    def __getitem__(self, key):
        value = dict.__getitem__(self, key)
        if _is_native_snapshot_scalar(value):
            return value
        cached = self._view_cache.get(key, _MISSING_NATIVE_VIEW)
        if cached is not _MISSING_NATIVE_VIEW:
            return cached
        wrapped = _wrap_native_snapshot_value(value)
        self._view_cache[key] = wrapped
        return wrapped

    def get(self, key, default=None):
        try:
            value = dict.__getitem__(self, key)
        except KeyError:
            return default
        if _is_native_snapshot_scalar(value):
            return value
        cached = self._view_cache.get(key, _MISSING_NATIVE_VIEW)
        if cached is not _MISSING_NATIVE_VIEW:
            return cached
        wrapped = _wrap_native_snapshot_value(value)
        self._view_cache[key] = wrapped
        return wrapped

    def items(self):
        return ((key, self[key]) for key in dict.__iter__(self))

    def values(self):
        return (self[key] for key in dict.__iter__(self))

    def copy(self):
        return {key: self[key] for key in dict.__iter__(self)}

    def __deepcopy__(self, memo):
        memo[id(self)] = self
        return self


class _NativeFrozenList(FrozenList):
    """Shallow, recursively read-only list view over native-owned values."""

    def __init__(self, values=()):
        list.__init__(self)
        self._view_cache = {}
        for value in values:
            list.append(self, value)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return [self[position] for position in range(*index.indices(len(self)))]
        if index < 0:
            index += len(self)
        if index < 0 or index >= len(self):
            raise IndexError("native snapshot sequence index out of range")
        value = list.__getitem__(self, index)
        if _is_native_snapshot_scalar(value):
            return value
        cached = self._view_cache.get(index, _MISSING_NATIVE_VIEW)
        if cached is not _MISSING_NATIVE_VIEW:
            return cached
        wrapped = _wrap_native_snapshot_value(value)
        self._view_cache[index] = wrapped
        return wrapped

    def __iter__(self):
        for index in range(len(self)):
            yield self[index]

    def __eq__(self, other):
        if isinstance(other, Sequence) and not isinstance(other, (str, bytes)):
            return list(self) == list(other)
        return NotImplemented

    def __deepcopy__(self, memo):
        memo[id(self)] = self
        return self


_MISSING_NATIVE_VIEW = object()


def _is_native_snapshot_scalar(value):
    # Scalar leaves are immutable already; caching them only adds hash-table
    # traffic and retains thousands of values during semantic projection.
    return value is None or isinstance(value, (str, bytes, int, float, bool))


def _wrap_native_snapshot_value(value):
    if isinstance(value, (_NativeFrozenDict, _NativeFrozenList)):
        return value
    if isinstance(value, Mapping):
        return _NativeFrozenDict(value)
    if isinstance(value, list):
        return _NativeFrozenList(value)
    if isinstance(value, tuple):
        return tuple(_wrap_native_snapshot_value(item) for item in value)
    return value


class _NativeSnapshotPlayers(Sequence):
    """Lazy immutable sequence of player records owned by one native handle."""

    def __init__(self, handle):
        self._handle = handle
        self._cache = {}

    def __len__(self):
        return int(self._handle.player_count())

    def _load_player(self, index):
        # C++ returns a fresh value tree from the pinned const snapshot. The
        # shallow wrappers make it recursively read-only without a second
        # recursive Python copy/freeze pass.
        return _NativeFrozenDict(self._handle.player(index))

    def __getitem__(self, index):
        if isinstance(index, slice):
            return [self[position] for position in range(*index.indices(len(self)))]
        index = int(index)
        size = len(self)
        if index < 0:
            index += size
        if index < 0 or index >= size:
            raise IndexError("native snapshot player index out of range")
        if index not in self._cache:
            self._cache[index] = self._load_player(index)
        return self._cache[index]

    def __iter__(self):
        for index in range(len(self)):
            yield self[index]

    def __eq__(self, other):
        if isinstance(other, Sequence) and not isinstance(other, (str, bytes)):
            return list(self) == list(other)
        return NotImplemented

    def __deepcopy__(self, memo):
        memo[id(self)] = self
        return self


class _NativeSnapshotMapping(Mapping):
    """Read-only mapping over one pinned native snapshot.

    The large combat event lists are converted to Python only when requested.
    Each deepcopy creates an independent Python materialization cache while
    retaining the immutable native snapshot value and its exact sequence.
    """

    _COMBAT_FIELDS = frozenset((
        "combat_damage_events",
        "combat_attack_events",
        "combat_death_events",
    ))

    def __init__(self, handle):
        self._handle = handle
        self._base = None
        self._combat_cache = {}
        self._players = None

    def _base_dict(self):
        if self._base is None:
            # Native handles materialize only envelope-level fields here;
            # player subtrees are fetched independently on first access.
            # Python fixture handles retain the legacy complete-dictionary path.
            envelope = getattr(self._handle, "to_envelope_dict", None)
            native_snapshot = envelope() if callable(envelope) else self._handle.to_dict()
            self._base = (
                native_snapshot
                if isinstance(native_snapshot, FrozenDict)
                else freeze_snapshot(native_snapshot)
            )
        return self._base

    def __getitem__(self, key):
        if key == "players" and callable(getattr(self._handle, "player", None)):
            if self._players is None:
                self._players = _NativeSnapshotPlayers(self._handle)
            return self._players
        if key in self._COMBAT_FIELDS:
            if key not in self._combat_cache:
                self._combat_cache[key] = freeze_snapshot(self._handle.combat_events(key))
            return self._combat_cache[key]
        return self._base_dict()[key]

    def __iter__(self):
        return iter(self._handle.keys())

    def __len__(self):
        return len(self._handle.keys())

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        return key in self._handle.keys()

    def keys(self):
        return self._handle.keys()

    def items(self):
        return ((key, self[key]) for key in self)

    def values(self):
        return (self[key] for key in self)

    def copy(self):
        return {key: self[key] for key in self}

    def _immutable(self, *_args, **_kwargs):
        raise TypeError("native audit snapshot is immutable")

    __setitem__ = _immutable
    __delitem__ = _immutable
    clear = _immutable
    pop = _immutable
    popitem = _immutable
    setdefault = _immutable
    update = _immutable
    __ior__ = _immutable

    def __deepcopy__(self, memo):
        # The handle pins a const native value and all Python materializations
        # are recursively frozen, so copying the mapping would only duplicate
        # immutable audit evidence.
        memo[id(self)] = self
        return self


class CppTFTLobbyWrapper:
    """Python adapter around one native C++ lobby containing eight players."""

    PLAYERS_PER_LOBBY = PLAYERS_PER_LOBBY
    ACTION_COMPONENTS = 6

    def __init__(self, seed: int | None = None, catalog_path: str | None = None, item_catalog_path: str | None = None, *, native_engine=None, enable_reward_audit: bool = False):
        native_seed = 0 if seed is None else int(seed)
        # Default to the catalog generated by scripts/generate_item_catalog.py.
        # Callers can still supply an explicit set catalog or test fixture.
        resolved_item_catalog = (
            Path(item_catalog_path).expanduser().resolve()
            if item_catalog_path
            else _REPO_ROOT / "data" / "itens.json"
        )
        self._owns_engine = native_engine is None
        if native_engine is not None:
            self._engine = native_engine
        else:
            # A globally exported marker must never turn on diagnostic capture
            # in a training Engine. Only Viewer callers opt in through the
            # dedicated reward-audit flag, and the marker is scoped to native
            # construction because the Engine snapshots its diagnostic mode.
            previous_viewer_marker = os.environ.get("TFT_VIEWER_DIAGNOSTICS")
            if enable_reward_audit:
                os.environ["TFT_VIEWER_DIAGNOSTICS"] = "1"
            else:
                os.environ.pop("TFT_VIEWER_DIAGNOSTICS", None)
            try:
                self._engine = _NativeTFTLobby(
                    native_seed,
                    "" if catalog_path is None else str(catalog_path),
                    str(resolved_item_catalog),
                )
            finally:
                if previous_viewer_marker is None:
                    os.environ.pop("TFT_VIEWER_DIAGNOSTICS", None)
                else:
                    os.environ["TFT_VIEWER_DIAGNOSTICS"] = previous_viewer_marker
        self._last_action_masks = None
        self._last_snapshot_metadata = None
        self._reward_audit_ledger = None
        if enable_reward_audit:
            # Full reward decomposition/provenance audit is cold-path Viewer
            # instrumentation. Training consumes the native reward arrays and
            # action events directly, without building per-step audit records.
            from reward_audit import RewardAuditLedger
            self._reward_audit_ledger = RewardAuditLedger()
        self._closed = False

    def grant_item_component(self, player_id: int, component_id: str) -> bool:
        """Forward a validated loot event into the authoritative native player state."""
        return bool(self._engine.grant_item_component(int(player_id), str(component_id)))

    def grant_completed_item(self, player_id: int, item_id: str) -> bool:
        """Forward a completed-item armory/loot event into the native player state."""
        return bool(self._engine.grant_completed_item(int(player_id), str(item_id)))

    @staticmethod
    def _normalize_action(action):
        if isinstance(action, dict):
            action_type = int(action.get("type", 6))
            if action_type == 7:
                values = [
                    action_type, action.get("item_slot", 0),
                    action.get("item_target", 0), 0, 0, 0,
                ]
            elif action_type == 8:
                values = [
                    action_type, action.get("component_first", 0),
                    action.get("component_second", 0),
                    action.get("item_target", 0), 0, 0,
                ]
            else:
                values = [
                    action_type,
                    action.get("shop_slot", 0),
                    action.get("bench_slot", action.get("bench_source", 0)),
                    action.get("board_target", 0),
                    action.get("board_source", 0),
                    action.get(
                        "board_move_target",
                        action.get(
                            "conditioned_board_target",
                            action.get("board_target", 0),
                        ),
                    ),
                ]
        else:
            values = list(action)
        if len(values) != CppTFTLobbyWrapper.ACTION_COMPONENTS:
            raise ValueError("Cada ação deve conter exatamente 6 componentes.")
        return [int(value) for value in values]

    _PACKED_ACTION_MASK_LAYOUT = (
        ("type_mask", (9,)),
        ("shop_mask", (5,)),
        ("bench_source_mask", (9,)),
        ("board_target_mask", (28,)),
        ("board_source_mask", (28,)),
        ("board_move_target_masks", (28, 28)),
        ("bench_move_source_mask", (9,)),
        ("bench_to_board_target_masks", (9, 28)),
        ("item_inventory_mask", (9,)),
        ("item_component_first_mask", (10,)),
        ("item_component_pair_masks", (10, 10)),
        ("item_target_mask", (37,)),
    )
    _PACKED_ACTION_MASK_WIDTH = 1280

    @staticmethod
    def _copy_action_masks(packed):
        """Materialize detached viewer masks from the canonical packed native buffer."""
        if not isinstance(packed, np.ndarray):
            raise TypeError("Action masks must arrive as the packed native NumPy carrier.")
        expected_shape = (
            CppTFTLobbyWrapper.PLAYERS_PER_LOBBY,
            CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH,
        )
        if packed.dtype != np.bool_ or packed.shape != expected_shape:
            raise RuntimeError(
                "Buffer compacto de action masks inválido: "
                f"dtype={packed.dtype}, shape={packed.shape}, esperado bool{expected_shape}."
            )
        owned = packed.copy()
        normalized = []
        for player_index in range(CppTFTLobbyWrapper.PLAYERS_PER_LOBBY):
            offset = 0
            player_masks = {}
            for key, shape in CppTFTLobbyWrapper._PACKED_ACTION_MASK_LAYOUT:
                width = int(np.prod(shape))
                player_masks[key] = owned[player_index, offset:offset + width].reshape(shape)
                offset += width
            if offset != CppTFTLobbyWrapper._PACKED_ACTION_MASK_WIDTH:
                raise RuntimeError("Layout compacto de action masks incompatível.")
            normalized.append(player_masks)
        return normalized

    @classmethod
    def _as_native_snapshot_mapping(cls, value):
        if value is None:
            raise RuntimeError("Snapshot nativo ausente.")
        if isinstance(value, Mapping):
            return value
        return _NativeSnapshotMapping(value)

    @classmethod
    def _copy_snapshot_metadata(cls, metadata):
        if not isinstance(metadata, Mapping):
            raise RuntimeError("Metadados do snapshot nativo inválidos.")
        copied = dict(metadata)
        native_snapshot = cls._as_native_snapshot_mapping(
            copied.get("native_state_snapshot")
        )
        copied["native_state_snapshot"] = cls._copy_native_state_snapshot(
            native_snapshot, copied
        )
        return copied

    @classmethod
    def _copy_native_state_snapshot(cls, value, expected_identity):
        if not isinstance(value, Mapping):
            raise RuntimeError("Snapshot nativo estruturado ausente ou inválido.")
        version = value.get("contract_version")
        expected_snapshot_version = 8
        if (
            value.get("contract_id") != "tft.native-state-snapshot"
            or isinstance(version, bool)
            or not isinstance(version, int)
            or version != expected_snapshot_version
        ):
            raise RuntimeError("Versão/identidade do contrato de snapshot estruturado incompatível.")
        geometry_version = value.get("board_geometry_version")
        board_rows = value.get("board_rows")
        board_columns = value.get("board_columns")
        if (
            value.get("board_geometry_id") != "tft.board-grid.rectangular-4x7"
            or isinstance(geometry_version, bool) or not isinstance(geometry_version, int) or geometry_version != 1
            or isinstance(board_rows, bool) or not isinstance(board_rows, int) or board_rows != 4
            or isinstance(board_columns, bool) or not isinstance(board_columns, int) or board_columns != 7
            or value.get("board_position_formula") != "row=slot/7;column=slot%7"
        ):
            raise RuntimeError("Snapshot estruturado contém contrato de geometria do board incompatível.")
        if value.get("source_namespace") != "tft.engine.observation-snapshot":
            raise RuntimeError("Namespace de sequência do snapshot estruturado incompatível.")
        if value.get("producer") != "TFTEngine::get_audit_snapshot":
            raise RuntimeError("Produtor do snapshot estruturado incompatível.")
        if value.get("engine_instance_id") != expected_identity["engine_instance_id"]:
            raise RuntimeError("Snapshot estruturado pertence a outra instância da Engine.")
        episode_id = value.get("episode_id")
        if isinstance(episode_id, bool) or not isinstance(episode_id, int) or episode_id < 0:
            raise RuntimeError("Snapshot estruturado contém episode_id inválido.")
        if episode_id != expected_identity["episode_id"]:
            raise RuntimeError("Snapshot estruturado pertence a outro episódio.")
        if "round" in expected_identity:
            snapshot_round = value.get("round")
            if (
                isinstance(snapshot_round, bool)
                or not isinstance(snapshot_round, int)
                or snapshot_round != expected_identity["round"]
            ):
                raise RuntimeError("Snapshot estruturado pertence a outro round.")
        snapshot_sequence = value.get("snapshot_sequence")
        if isinstance(snapshot_sequence, bool) or not isinstance(snapshot_sequence, int) or snapshot_sequence < 0:
            raise RuntimeError("Snapshot estruturado contém snapshot_sequence inválida.")
        if snapshot_sequence != expected_identity["decision_sequence"]:
            raise RuntimeError("Snapshot estruturado não corresponde à sequência publicada.")
        player_sequences = value.get("player_decision_sequences")
        if (
            not isinstance(player_sequences, list)
            or len(player_sequences) != cls.PLAYERS_PER_LOBBY
            or any(isinstance(seq, bool) or not isinstance(seq, int) or seq < 0 for seq in player_sequences)
        ):
            raise RuntimeError("Snapshot estruturado contém sequências individuais inválidas.")
        if player_sequences != expected_identity["player_decision_sequences"]:
            raise RuntimeError("Snapshot estruturado não corresponde às sequências individuais publicadas.")
        pool = value.get("shared_pool")
        if not isinstance(pool, dict):
            raise RuntimeError("Snapshot estruturado sem shared_pool nativo.")
        pool_version = pool.get("contract_version")
        if (
            pool.get("contract_id") != "tft.shared-champion-pool-snapshot"
            or isinstance(pool_version, bool)
            or not isinstance(pool_version, int)
            or pool_version != 2
            or pool.get("producer") != "UnitPool::available"
        ):
            raise RuntimeError("Contrato do snapshot compartilhado de pool incompatível.")
        inherited_pool_envelope = (
            "source_namespace", "engine_instance_id", "episode_id",
            "snapshot_sequence", "player_decision_sequences",
        )
        if any(key in pool for key in inherited_pool_envelope):
            raise RuntimeError(
                "Snapshot do pool duplicou campos do envelope nativo; "
                "a correlação deve ser herdada do AuditSnapshot."
            )
        total_available = pool.get("total_available")
        if isinstance(total_available, bool) or not isinstance(total_available, int) or total_available < 0:
            raise RuntimeError("Snapshot do pool contém total_available inválido.")
        champions = pool.get("champions")
        if not isinstance(champions, list) or not champions:
            raise RuntimeError("Snapshot do pool não contém catálogo de campeões.")
        seen_ids, seen_names, available_sum = set(), set(), 0
        for row in champions:
            if not isinstance(row, dict):
                raise RuntimeError("Registro de campeão inválido no snapshot do pool.")
            champion_id, name = row.get("champion_internal_id"), row.get("champion_id")
            cost, initial, available = row.get("cost"), row.get("initial_count"), row.get("available_count")
            if (
                isinstance(champion_id, bool) or not isinstance(champion_id, int) or champion_id < 0
                or not isinstance(name, str) or not name
                or isinstance(cost, bool) or not isinstance(cost, int) or not 1 <= cost <= 5
                or isinstance(initial, bool) or not isinstance(initial, int) or initial <= 0
                or isinstance(available, bool) or not isinstance(available, int)
                or not 0 <= available <= initial
                or champion_id in seen_ids or name in seen_names
            ):
                raise RuntimeError("Registro de campeão inválido/duplicado no snapshot do pool.")
            seen_ids.add(champion_id)
            seen_names.add(name)
            available_sum += available
        if available_sum != total_available:
            raise RuntimeError("Total do pool não corresponde à soma das disponibilidades por campeão.")

        inherited_event_envelope = {
            "engine_instance_id", "episode_id", "snapshot_sequence",
            "player_decision_sequence",
        }
        temporal_contract_id = value.get("temporal_contract_id")
        temporal_contract_version = value.get("temporal_contract_version")
        temporal_retention = value.get("temporal_retention_events")
        temporal_complete = value.get("temporal_history_complete")
        temporal_rows = value.get("temporal_events")
        if temporal_contract_id is not None:
            if (
                temporal_contract_id != "tft.engine.temporal-history"
                or isinstance(temporal_contract_version, bool) or temporal_contract_version != 1
                or isinstance(temporal_retention, bool) or temporal_retention != 256
                or not isinstance(temporal_complete, bool)
                or not isinstance(temporal_rows, Sequence)
                or isinstance(temporal_rows, (str, bytes))
                or len(temporal_rows) > temporal_retention
            ):
                raise RuntimeError("Snapshot estruturado contém contrato temporal inválido.")
            previous_temporal_sequence = 0
            seen_temporal_ids = set()
            for row in temporal_rows:
                if not isinstance(row, Mapping):
                    raise RuntimeError("Snapshot estruturado contém TemporalEvent inválido.")
                sequence = row.get("global_sequence")
                player_id = row.get("player_id")
                if (
                    row.get("contract_id") != "tft.engine.temporal-event"
                    or row.get("contract_version") != 1
                    or row.get("engine_instance_id") != value.get("engine_instance_id")
                    or row.get("episode_id") != value.get("episode_id")
                    or not isinstance(row.get("event_id"), str) or not row["event_id"].strip()
                    or isinstance(sequence, bool) or not isinstance(sequence, int)
                    or sequence <= previous_temporal_sequence
                    or row.get("scope") not in ("player", "lobby")
                    or isinstance(player_id, bool) or not isinstance(player_id, int)
                    or (row.get("scope") == "player" and not 0 <= player_id < cls.PLAYERS_PER_LOBBY)
                    or (row.get("scope") == "lobby" and player_id != -1)
                    or not isinstance(row.get("delayed"), bool)
                ):
                    raise RuntimeError("TemporalEvent possui identidade/ordenação/owner inválido.")
                if row["event_id"] in seen_temporal_ids:
                    raise RuntimeError("Snapshot temporal contém event_id duplicado.")
                seen_temporal_ids.add(row["event_id"])
                previous_temporal_sequence = sequence
                causal_id = row.get("causal_event_id", "")
                if causal_id:
                    source_sequence = row.get("source_player_decision_sequence")
                    observed_sequence = row.get("observed_player_decision_sequence")
                    if (
                        not isinstance(causal_id, str)
                        or isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
                        or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
                        or source_sequence >= observed_sequence
                    ):
                        raise RuntimeError("TemporalEvent possui referência causal inválida.")
            anchor_rows = value.get("temporal_causal_anchor_ids")
            if not isinstance(anchor_rows, Sequence) or isinstance(anchor_rows, (str, bytes)) or len(anchor_rows) != cls.PLAYERS_PER_LOBBY:
                raise RuntimeError("Snapshot temporal sem causal anchors por jogador.")
            for player_id, anchors in enumerate(anchor_rows):
                if not isinstance(anchors, Sequence) or isinstance(anchors, (str, bytes)) or len(anchors) != 2:
                    raise RuntimeError(f"Causal anchors inválidos para jogador {player_id}.")
                for anchor in anchors:
                    if (
                        anchor and not isinstance(anchor, str)
                    ) or (
                        temporal_complete and anchor and anchor not in seen_temporal_ids
                    ):
                        raise RuntimeError(f"Causal anchor inválido para jogador {player_id}.")

        parent_combat_sequence = value.get("combat_sequence")
        if (
            isinstance(parent_combat_sequence, bool)
            or not isinstance(parent_combat_sequence, int)
            or parent_combat_sequence < 0
        ):
            raise RuntimeError("Snapshot estruturado contém combat_sequence inválido.")
        # NativeAuditSnapshotHandle validates every event sequence against the
        # pinned parent combat_sequence in C++ before publishing this view.
        # Dict-backed fixtures retain the full Python-side validation path.
        if not isinstance(value, _NativeSnapshotMapping):
            for field in ("combat_damage_events", "combat_attack_events", "combat_death_events"):
                rows = value.get(field)
                if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
                    raise RuntimeError(f"Snapshot estruturado contém {field} inválido.")
                for row in rows:
                    sequence = row.get("combat_sequence")
                    if "round" in row:
                        raise RuntimeError(f"{field} duplicou round do envelope pai.")
                    if (
                        isinstance(sequence, bool) or not isinstance(sequence, int)
                        or sequence <= 0 or sequence > parent_combat_sequence
                    ):
                        raise RuntimeError(f"{field} contém combat_sequence inválido.")

        event_contracts = (
            ("economy_resolution_events", "tft.economy-resolution-event",
             "tft.economy-engine.resolve-round", "EconomyEngine::resolve_round"),
            ("pvp_result_credit_events", "tft.pvp-result-credit-event",
             "tft.economy-engine.register-pvp-win", "EconomyEngine::register_pvp_win"),
        )
        for field, contract_id, source_namespace, producer in event_contracts:
            rows = value.get(field)
            if not isinstance(rows, list):
                raise RuntimeError(f"Snapshot estruturado contém {field} inválido.")
            for row in rows:
                version = row.get("contract_version") if isinstance(row, dict) else None
                if (
                    not isinstance(row, dict)
                    or row.get("contract_id") != contract_id
                    or isinstance(version, bool) or not isinstance(version, int) or version != 2
                    or row.get("source_namespace") != source_namespace
                    or row.get("producer") != producer
                ):
                    raise RuntimeError(f"Contrato de evento incompatível em {field}.")
                if inherited_event_envelope.intersection(row):
                    raise RuntimeError(
                        f"{field} duplicou identidade/sequence do envelope pai."
                    )
                if field == "economy_resolution_events":
                    player_id = row.get("player_id")
                    if (
                        isinstance(player_id, bool) or not isinstance(player_id, int)
                        or not 0 <= player_id < cls.PLAYERS_PER_LOBBY
                    ):
                        raise RuntimeError(
                            "economy_resolution_events contém player_id sem sequência no envelope pai."
                        )
                if field == "pvp_result_credit_events":
                    winner_id = row.get("winner_player_id")
                    loser_id = row.get("loser_player_id")
                    if (
                        isinstance(winner_id, bool) or not isinstance(winner_id, int)
                        or isinstance(loser_id, bool) or not isinstance(loser_id, int)
                        or not 0 <= winner_id < cls.PLAYERS_PER_LOBBY
                        or not 0 <= loser_id < cls.PLAYERS_PER_LOBBY
                        or winner_id == loser_id
                    ):
                        raise RuntimeError(
                            "pvp_result_credit_events contém owners sem sequência no envelope pai."
                        )
                    sequence = row.get("combat_sequence")
                    if "round" in row:
                        raise RuntimeError(
                            "pvp_result_credit_events duplicou round do envelope pai."
                        )
                    if (
                        isinstance(sequence, bool) or not isinstance(sequence, int)
                        or sequence <= 0 or sequence > parent_combat_sequence
                    ):
                        raise RuntimeError(
                            "pvp_result_credit_events contém combat_sequence inválido."
                        )

        players = value.get("players")
        if not isinstance(players, Sequence) or len(players) != cls.PLAYERS_PER_LOBBY:
            raise RuntimeError("Snapshot estruturado não contém exatamente oito jogadores.")
        expected_slots = {"board": 28, "bench": 9, "shop": 5}
        # Unit UUID is scoped by Engine/episode/player. One active copy may
        # occupy exactly one board, bench or shop slot in this snapshot.
        seen_unit_uuids = set()
        for player_id, player in enumerate(players):
            actual_player_id = player.get("player_id") if isinstance(player, dict) else None
            anti_loop = player.get("anti_loop_history") if isinstance(player, Mapping) else None
            if temporal_contract_id is not None:
                if (
                    not isinstance(anti_loop, Mapping)
                    or anti_loop.get("contract_id") != "tft.engine.anti-loop-history"
                    or anti_loop.get("contract_version") != 1
                ):
                    raise RuntimeError(f"Jogador {player_id} sem contrato tipado de histórico anti-loop.")
                aligned_history = (
                    ("state_visit_hashes", "state_visit_counts", "state_visit_rounds", "state_visit_repeated"),
                )
                for fields in aligned_history:
                    lengths = [len(anti_loop.get(field, ())) for field in fields
                               if isinstance(anti_loop.get(field), Sequence)]
                    if len(lengths) != len(fields) or len(set(lengths)) != 1:
                        raise RuntimeError(f"Histórico anti-loop desalinhado para jogador {player_id}.")
                for field, limit in (("position_history_hashes", 20), ("move_history", 20), ("blocked_moves", 10), ("state_visit_hashes", 96)):
                    rows = anti_loop.get(field)
                    if not isinstance(rows, Sequence) or len(rows) > limit:
                        raise RuntimeError(f"Histórico anti-loop excede limite em {field} para jogador {player_id}.")
                positions = anti_loop.get("position_history")
                position_hashes = anti_loop.get("position_history_hashes")
                if (
                    not isinstance(positions, Sequence) or isinstance(positions, (str, bytes))
                    or not isinstance(position_hashes, Sequence)
                    or len(positions) != len(position_hashes) or len(positions) > 20
                ):
                    raise RuntimeError(f"Anti-loop position history inválido para jogador {player_id}.")
                for position, fingerprint in zip(positions, position_hashes):
                    if not isinstance(position, Mapping):
                        raise RuntimeError(f"Anti-loop position record inválido para jogador {player_id}.")
                    board_identities = position.get("board_unit_identities")
                    bench_identities = position.get("bench_unit_identities")
                    if (
                        not isinstance(board_identities, Sequence) or len(board_identities) != expected_slots["board"]
                        or not isinstance(bench_identities, Sequence) or len(bench_identities) != expected_slots["bench"]
                        or position.get("fingerprint") != fingerprint
                    ):
                        raise RuntimeError(f"Anti-loop position identity layout inválido para jogador {player_id}.")
                    if any(not isinstance(identity, str) for identity in (*board_identities, *bench_identities)):
                        raise RuntimeError(f"Anti-loop position identity inválida para jogador {player_id}.")
            if (
                isinstance(actual_player_id, bool)
                or not isinstance(actual_player_id, int)
                or actual_player_id != player_id
            ):
                raise RuntimeError(f"Registro estruturado desalinhado para jogador {player_id}.")
            for field, expected_count in expected_slots.items():
                units = player.get(field)
                if not isinstance(units, list) or len(units) != expected_count:
                    raise RuntimeError(f"Snapshot do jogador {player_id} possui cardinalidade inválida em {field}.")
                for slot, unit in enumerate(units):
                    if not isinstance(unit, dict) or not isinstance(unit.get("occupied"), bool):
                        raise RuntimeError(f"Registro de unidade inválido em {field}[{slot}], jogador {player_id}.")
                    trait_names = unit.get("trait_names")
                    if (
                        not isinstance(trait_names, list)
                        or any(not isinstance(trait, str) or not trait for trait in trait_names)
                        or len(trait_names) != len(set(trait_names))
                    ):
                        raise RuntimeError("Unidade contém trait_names inválido ou duplicado.")
                    if not unit["occupied"] and trait_names:
                        raise RuntimeError("Slot vazio não pode declarar trait_names.")
                    if unit["occupied"]:
                        if not isinstance(unit.get("champion_id"), str) or not unit["champion_id"]:
                            raise RuntimeError("Unidade ocupada sem champion_id nativo.")
                        if not isinstance(unit.get("uuid"), str) or not unit["uuid"]:
                            raise RuntimeError("Unidade ocupada sem UUID nativo.")
                        if unit["uuid"] in seen_unit_uuids:
                            raise RuntimeError("UUID de UnitInstance duplicado entre owners/slots ativos.")
                        seen_unit_uuids.add(unit["uuid"])
                        star, cost, items = unit.get("star"), unit.get("cost"), unit.get("items")
                        if isinstance(star, bool) or not isinstance(star, int) or not 1 <= star <= 3:
                            raise RuntimeError("Unidade ocupada com nível de estrela inválido.")
                        if isinstance(cost, bool) or not isinstance(cost, int) or cost < 0:
                            raise RuntimeError("Unidade ocupada com custo de catálogo inválido.")
                        if not isinstance(items, list) or any(not isinstance(item, str) for item in items):
                            raise RuntimeError("Lista de itens da unidade inválida.")
                        role = unit.get("role")
                        if isinstance(role, bool) or not isinstance(role, int) or not 0 <= role <= 4:
                            raise RuntimeError("Unidade ocupada com role de alvo inválido.")
                        for stat_field in (
                            "attack_damage", "attack_speed", "max_health", "armor", "magic_resist"
                        ):
                            stat_value = unit.get(stat_field)
                            if (
                                isinstance(stat_value, bool)
                                or not isinstance(stat_value, (int, float))
                                or not np.isfinite(float(stat_value))
                                or float(stat_value) < 0.0
                            ):
                                raise RuntimeError(f"Perfil de alvo nativo inválido: {stat_field}.")
            offer_revisions = player.get("shop_offer_revisions")
            if (not isinstance(offer_revisions, list) or len(offer_revisions) != expected_slots["shop"] or any(isinstance(x, bool) or not isinstance(x, int) or x < 0 for x in offer_revisions)):
                raise RuntimeError(f"Snapshot do jogador {player_id} contém revisões de oferta inválidas.")
            for slot, offer in enumerate(player["shop"]):
                if offer["occupied"] and offer_revisions[slot] == 0:
                    raise RuntimeError("Oferta ocupada sem revisão nativa de identidade.")
            pending_flag = player.get("pending_anvil")
            pending_sequence = player.get("pending_anvil_sequence")
            pending_kind = player.get("pending_anvil_kind")
            if (
                not isinstance(pending_flag, bool)
                or isinstance(pending_sequence, bool)
                or not isinstance(pending_sequence, int)
                or pending_sequence < 0
                or isinstance(pending_kind, bool)
                or not isinstance(pending_kind, int)
            ):
                raise RuntimeError(f"Snapshot do jogador {player_id} contém identidade de bigorna inválida.")
            if pending_flag and (
                pending_sequence == 0 or pending_kind not in (0, 1)
                or not player.get("pending_anvil_options")
            ):
                raise RuntimeError("Bigorna pendente sem sequência, tipo ou opções válidas.")
            if not pending_flag and (pending_sequence != 0 or pending_kind != -1 or player.get("pending_anvil_options")):
                raise RuntimeError("Identidade de bigorna presente sem escolha pendente.")
            action_count = player.get("actions_taken_this_round")
            move_ages = player.get("board_move_age")
            if isinstance(action_count, bool) or not isinstance(action_count, int) or action_count < 0:
                raise RuntimeError("Snapshot estruturado contém actions_taken_this_round inválido.")
            if (
                not isinstance(move_ages, (list, tuple))
                or len(move_ages) != 28
                or any(isinstance(age, bool) or not isinstance(age, int) or age < 0 for age in move_ages)
            ):
                raise RuntimeError("Snapshot estruturado contém board_move_age inválido.")
            for field in ("item_components", "item_inventory", "item_component_catalog", "pending_anvil_options"):
                values = player.get(field)
                if not isinstance(values, list) or any(not isinstance(item, str) for item in values):
                    raise RuntimeError(f"Campo estruturado {field} inválido para jogador {player_id}.")
            # Dict-backed fixtures have no native producer boundary, so keep
            # their defensive Python validation here. For a pinned native
            # snapshot, the semantic projection is the single authority for
            # item-feature shape, finiteness and [0, 1] checks before PPO use.
            # Avoid allocating six temporary NumPy arrays here only to repeat
            # those checks during project_native_player_state().
            if not isinstance(value, _NativeSnapshotMapping):
                semantic_item_shapes = {
                    "item_component_features": (10,),
                    "item_inventory_features": (9, 17),
                    "item_recipe_features": (100, 17),
                    "item_inventory_target_fit": (9, 37),
                    "item_recipe_target_fit": (100, 37),
                    "pending_anvil_option_features": (9, 11),
                }
                for field, expected_shape in semantic_item_shapes.items():
                    try:
                        values = np.asarray(player.get(field), dtype=np.float32)
                    except (TypeError, ValueError) as exc:
                        raise RuntimeError(f"Snapshot estruturado contém {field} inválido.") from exc
                    if values.shape != expected_shape or not np.isfinite(values).all():
                        raise RuntimeError(f"Snapshot estruturado contém {field} com shape/valores inválidos.")
            for field in ("item_component_counts", "item_inventory_counts"):
                rows = player.get(field)
                if not isinstance(rows, list): raise RuntimeError(f"Snapshot estruturado sem {field}.")
                seen = set()
                for row in rows:
                    if (not isinstance(row, dict) or not isinstance(row.get("catalog_id"), str) or not row["catalog_id"] or row["catalog_id"] in seen or isinstance(row.get("count"), bool) or not isinstance(row.get("count"), int) or row["count"] <= 0): raise RuntimeError(f"Snapshot estruturado contém {field} inválido.")
                    seen.add(row["catalog_id"])
            equipped = player.get("equipped_items")
            if not isinstance(equipped, list): raise RuntimeError("Snapshot estruturado sem equipped_items.")
            for row in equipped:
                if (not isinstance(row, dict) or not isinstance(row.get("unit_uuid"), str) or not row["unit_uuid"] or row.get("location") not in ("board", "bench") or isinstance(row.get("slot"), bool) or not isinstance(row.get("slot"), int) or not 0 <= row["slot"] < (28 if row["location"] == "board" else 9) or not isinstance(row.get("catalog_id"), str) or not row["catalog_id"]): raise RuntimeError("Snapshot estruturado contém equipped_items inválido.")
            retired_flag = player.get("item_ownership_retired")
            if not isinstance(retired_flag, bool):
                raise RuntimeError("Snapshot estruturado contém item_ownership_retired inválido.")
            retired_count_fields = ("retired_item_component_counts", "retired_item_inventory_counts")
            for field in retired_count_fields:
                rows = player.get(field)
                if not isinstance(rows, list):
                    raise RuntimeError(f"Snapshot estruturado sem {field}.")
                seen = set()
                for row in rows:
                    if (not isinstance(row, dict) or not isinstance(row.get("catalog_id"), str) or not row["catalog_id"] or row["catalog_id"] in seen or isinstance(row.get("count"), bool) or not isinstance(row.get("count"), int) or row["count"] <= 0):
                        raise RuntimeError(f"Snapshot estruturado contém {field} inválido.")
                    seen.add(row["catalog_id"])
            retired_equipped = player.get("retired_equipped_item_counts")
            if not isinstance(retired_equipped, list):
                raise RuntimeError("Snapshot estruturado sem retired_equipped_item_counts.")
            retired_equipped_seen = set()
            for row in retired_equipped:
                key = (row.get("unit_uuid"), row.get("catalog_id")) if isinstance(row, dict) else None
                if (not isinstance(row, dict) or not isinstance(row.get("unit_uuid"), str) or not row["unit_uuid"] or not isinstance(row.get("catalog_id"), str) or not row["catalog_id"] or key in retired_equipped_seen or isinstance(row.get("count"), bool) or not isinstance(row.get("count"), int) or row["count"] <= 0):
                    raise RuntimeError("Snapshot estruturado contém retired_equipped_item_counts inválido.")
                retired_equipped_seen.add(key)
            retired_anvils = player.get("retired_pending_anvils")
            if not isinstance(retired_anvils, list):
                raise RuntimeError("Snapshot estruturado sem retired_pending_anvils.")
            retired_anvil_sequences = set()
            for row in retired_anvils:
                if (not isinstance(row, dict) or isinstance(row.get("sequence"), bool) or not isinstance(row.get("sequence"), int) or row["sequence"] <= 0 or row["sequence"] in retired_anvil_sequences or isinstance(row.get("kind"), bool) or row.get("kind") not in (0, 1) or not isinstance(row.get("options"), list) or not row["options"] or any(not isinstance(option, str) or not option for option in row["options"])):
                    raise RuntimeError("Snapshot estruturado contém retired_pending_anvils inválido.")
                retired_anvil_sequences.add(row["sequence"])
            strategic = player.get("strategic_state")
            if not isinstance(strategic, dict):
                raise RuntimeError("Snapshot estruturado sem strategic_state dos owners nativos.")
            strategic_version = strategic.get("contract_version")
            if (
                strategic.get("contract_id") != "tft.strategic-owner-observation"
                or isinstance(strategic_version, bool)
                or not isinstance(strategic_version, int)
                or strategic_version != 4
                or strategic.get("producer") != "TFTEngine::get_audit_snapshot"
                or strategic.get("source_namespace") != "tft.engine.strategic-owners"
            ):
                raise RuntimeError("Contrato de strategic_state incompatível.")
            for field, expected in (
                ("episode_id", episode_id),
                ("player_decision_sequence", player_sequences[player_id]),
                ("player_id", player_id),
                ("round", value.get("round")),
            ):
                actual = strategic.get(field)
                if isinstance(actual, bool) or not isinstance(actual, int) or actual != expected:
                    raise RuntimeError(f"Strategic owner snapshot diverge em {field}.")
            strategic_context_sequence = strategic.get("strategic_context_sequence")
            if (
                isinstance(strategic_context_sequence, bool)
                or not isinstance(strategic_context_sequence, int)
                or strategic_context_sequence < 0
            ):
                raise RuntimeError("Strategic owner snapshot inválido em strategic_context_sequence.")
            valid_fields = (
                "active_composition_valid", "composition_target_level_valid",
                "composition_target_level_evidence_current", "direction_valid",
                "pivot_candidate_valid", "opportunity_cost_available",
            )
            if any(not isinstance(strategic.get(field), bool) for field in valid_fields):
                raise RuntimeError("Validade dos strategic owners deve ser booleana.")
            target_level_valid = strategic["composition_target_level_valid"]
            target_level_evidence_current = strategic["composition_target_level_evidence_current"]
            target_level = strategic.get("composition_target_level")
            target_level_previous = strategic.get("composition_target_level_previous")
            target_level_revision_reason = strategic.get("composition_target_level_revision_reason")
            target_level_plan_version = strategic.get("composition_target_level_plan_version")
            target_level_composition_version = strategic.get("composition_target_level_composition_version")
            target_level_selected_round = strategic.get("composition_target_level_selected_round")
            target_level_composition_id = strategic.get("composition_target_level_composition_id")
            target_level_reason = strategic.get("composition_target_level_reason")
            target_level_provenance = strategic.get("composition_target_level_provenance")
            target_level_evidence = strategic.get("composition_target_level_evidence")
            if (
                isinstance(target_level, bool) or not isinstance(target_level, int)
                or isinstance(target_level_previous, bool) or not isinstance(target_level_previous, int)
                or not isinstance(target_level_revision_reason, str)
                or isinstance(target_level_plan_version, bool) or not isinstance(target_level_plan_version, int)
                or isinstance(target_level_composition_version, bool) or not isinstance(target_level_composition_version, int)
                or isinstance(target_level_selected_round, bool) or not isinstance(target_level_selected_round, int)
                or not isinstance(target_level_composition_id, str)
                or not isinstance(target_level_reason, str)
                or not isinstance(target_level_provenance, str)
                or not isinstance(target_level_evidence, dict)
            ):
                raise RuntimeError("Plano de target level possui campos inválidos.")
            evidence_mask = target_level_evidence.get("available_mask")
            if (
                isinstance(evidence_mask, bool) or not isinstance(evidence_mask, int)
                or evidence_mask < 0 or evidence_mask & ~2047
            ):
                raise RuntimeError("Máscara de evidências do target level inválida.")
            if target_level_previous > 0 and not target_level_revision_reason:
                raise RuntimeError("Revisão do target level sem justificativa.")
            if target_level_valid and target_level_previous > 0 and target_level_previous == target_level:
                raise RuntimeError("Revisão do target level não alterou o nível.")
            if target_level_valid:
                if (
                    not strategic["active_composition_valid"]
                    or not 1 <= target_level <= 10
                    or target_level_plan_version <= 0
                    or target_level_composition_version != strategic.get("active_composition_version")
                    or target_level_composition_id != strategic.get("active_composition_id")
                    or target_level_selected_round <= 0
                    or target_level_selected_round > value.get("round", 0)
                    or not target_level_reason
                    or target_level_provenance != "native.composition-target-level.v1"
                ):
                    raise RuntimeError("Plano de target level inválido ou desacoplado da composição ativa.")
                if target_level_evidence_current:
                    if (
                        evidence_mask != 2047
                        or target_level_evidence.get("round") != value.get("round")
                        or target_level_evidence.get("stage") != value.get("stage")
                        or target_level_evidence.get("current_level") != player.get("level")
                        or target_level_evidence.get("gold") != player.get("gold")
                        or abs(float(target_level_evidence.get("hp", -1.0)) - float(player.get("hp", -2.0))) > 1e-6
                        or not target_level_evidence.get("main_carry_available")
                        or not 1 <= target_level_evidence.get("main_carry_cost", 0) <= 5
                        or target_level_evidence.get("target_unit_count", 0) <= 0
                        or target_level_evidence.get("available_target_units", 0) > target_level_evidence.get("target_unit_count", 0)
                        or target_level_evidence.get("target_unit_cost_total", 0) <= 0
                    ):
                        raise RuntimeError("Evidências atuais do target level não correspondem ao snapshot.")
            elif target_level != 0 or target_level_evidence_current:
                raise RuntimeError("Target level indisponível não pode publicar um valor ou evidência atual.")
            def validate_ids(field):
                ids = strategic.get(field)
                if (
                    not isinstance(ids, list)
                    or any(isinstance(item, bool) or not isinstance(item, int) or item < 0 for item in ids)
                    or len(ids) != len(set(ids))
                ):
                    raise RuntimeError(f"Strategic owner contém IDs inválidos em {field}.")
                return set(ids)
            active_ids = validate_ids("active_unit_ids")
            core_ids = validate_ids("active_core_unit_ids")
            direction_ids = validate_ids("direction_reference_unit_ids")
            pivot_ids = validate_ids("pivot_reference_unit_ids")
            progress_rows = strategic.get("unit_copy_progress")
            if not isinstance(progress_rows, list):
                raise RuntimeError("Strategic owner snapshot sem unit_copy_progress nativo.")
            progress_ids = set()
            for row in progress_rows:
                if not isinstance(row, dict):
                    raise RuntimeError("unit_copy_progress contém registro inválido.")
                champion_id = row.get("champion_internal_id")
                copies = row.get("owned_copy_equivalent")
                toward_next = row.get("copies_toward_next_star")
                highest_star = row.get("highest_star")
                if (
                    isinstance(champion_id, bool) or not isinstance(champion_id, int) or champion_id < 0
                    or champion_id in progress_ids
                    or isinstance(copies, bool) or not isinstance(copies, int) or not 1 <= copies <= 9
                    or isinstance(toward_next, bool) or not isinstance(toward_next, int) or not 0 <= toward_next <= 2
                    or isinstance(highest_star, bool) or not isinstance(highest_star, int) or not 1 <= highest_star <= 3
                    or (highest_star == 3 and toward_next != 0)
                ):
                    raise RuntimeError("unit_copy_progress contém valores nativos inválidos.")
                progress_ids.add(champion_id)
            if not core_ids.issubset(active_ids):
                raise RuntimeError("Core units devem pertencer à composição ativa.")
            if not strategic["active_composition_valid"] and (active_ids or core_ids):
                raise RuntimeError("Composição inválida não pode publicar membros.")
            if strategic["active_composition_valid"] and (
                not isinstance(strategic.get("active_composition_id"), str)
                or not strategic["active_composition_id"]
                or isinstance(strategic.get("active_composition_version"), bool)
                or not isinstance(strategic.get("active_composition_version"), int)
                or strategic["active_composition_version"] <= 0
            ):
                raise RuntimeError("Identidade/versão da composição ativa inválida.")
            if not strategic["direction_valid"] and direction_ids:
                raise RuntimeError("Direção inválida não pode publicar referências.")
            if strategic["direction_valid"] and (
                not isinstance(strategic.get("direction_identity"), str)
                or not strategic["direction_identity"]
            ):
                raise RuntimeError("Identidade da direção nativa inválida.")
            if not strategic["pivot_candidate_valid"] and pivot_ids:
                raise RuntimeError("Pivot inválido não pode publicar referências.")
            if strategic["pivot_candidate_valid"] and (
                not isinstance(strategic.get("pivot_candidate_identity"), str)
                or not strategic["pivot_candidate_identity"]
                or not isinstance(strategic.get("pivot_target_composition_identity"), str)
                or not strategic["pivot_target_composition_identity"]
                or isinstance(strategic.get("pivot_source_composition_version"), bool)
                or not isinstance(strategic.get("pivot_source_composition_version"), int)
                or strategic["pivot_source_composition_version"] <= 0
            ):
                raise RuntimeError("Identidade/versão do pivot nativo inválida.")
            opportunity_rows = strategic.get("opportunity_costs")
            if not isinstance(opportunity_rows, list):
                raise RuntimeError("Strategic owner snapshot sem opportunity_costs nativo.")
            opportunity_ids = set()
            for row in opportunity_rows:
                if not isinstance(row, dict):
                    raise RuntimeError("opportunity_costs contém registro inválido.")
                champion_id = row.get("champion_internal_id")
                amount = row.get("value")
                uncertainty = row.get("uncertainty")
                horizon = row.get("horizon_rounds")
                source = row.get("source")
                value_basis = row.get("value_basis")
                forgone = row.get("forgone_candidate_id")
                if (
                    isinstance(champion_id, bool) or not isinstance(champion_id, int) or champion_id < 0
                    or champion_id in opportunity_ids
                    or isinstance(amount, bool) or not isinstance(amount, (int, float)) or not np.isfinite(amount) or amount < 0
                    or isinstance(uncertainty, bool) or not isinstance(uncertainty, (int, float)) or not np.isfinite(uncertainty) or not 0 <= uncertainty < 1
                    or isinstance(horizon, bool) or not isinstance(horizon, int) or horizon <= 0
                    or source != "same_snapshot_competing_alternative.v1"
                    or value_basis not in ("contextual_action_score.v1", "native_board_contribution.v1")
                    or not isinstance(forgone, str) or not forgone
                ):
                    raise RuntimeError("opportunity_costs contém evidência nativa inválida.")
                opportunity_ids.add(champion_id)
            if strategic["opportunity_cost_available"] != bool(opportunity_ids):
                raise RuntimeError("Disponibilidade de opportunity cost diverge das evidências nativas.")

            planner_valid = strategic.get("planner_outputs_valid")
            strategic_failed = strategic.get("strategic_refresh_failed")
            failure_reason = strategic.get("strategic_refresh_failure_reason")
            planner_sequence = strategic.get("planner_output_sequence")
            if (
                not isinstance(planner_valid, bool)
                or not isinstance(strategic_failed, bool)
                or not isinstance(failure_reason, str)
                or strategic_failed != bool(failure_reason)
                or isinstance(planner_sequence, bool)
                or not isinstance(planner_sequence, int)
                or planner_sequence < 0
            ):
                raise RuntimeError("Estado de planner/refresh estratégico inválido.")
            priority_rows = strategic.get("unit_priorities")
            lineup_fields = (
                "lineup_selected_unit_ids", "lineup_entry_unit_ids",
                "lineup_exit_unit_ids", "lineup_deferred_unit_ids",
            )
            if not isinstance(priority_rows, list):
                raise RuntimeError("Strategic owner snapshot sem unit_priorities nativo.")
            lineup_ids = {}
            for field in lineup_fields:
                values = strategic.get(field)
                if (
                    not isinstance(values, list)
                    or any(isinstance(item, bool) or not isinstance(item, int) or item < 0 for item in values)
                    or len(values) != len(set(values))
                ):
                    raise RuntimeError(f"Strategic owner contém IDs inválidos em {field}.")
                lineup_ids[field] = set(values)
            if planner_valid:
                if planner_sequence != strategic_context_sequence:
                    raise RuntimeError("Saídas do planner não pertencem à sequência estratégica atual.")
                priority_ids = set()
                for row in priority_rows:
                    if not isinstance(row, dict):
                        raise RuntimeError("unit_priorities contém registro inválido.")
                    champion_id = row.get("champion_internal_id")
                    priority = row.get("priority")
                    intent = row.get("intent")
                    confidence = row.get("confidence")
                    target_star = row.get("target_star")
                    sale_restricted = row.get("sale_restricted")
                    if (
                        isinstance(champion_id, bool) or not isinstance(champion_id, int) or champion_id < 0
                        or champion_id in priority_ids
                        or isinstance(priority, bool) or not isinstance(priority, int) or priority < 0
                        or isinstance(intent, bool) or not isinstance(intent, int) or not 0 <= intent <= 6
                        or isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not np.isfinite(confidence) or not 0 <= confidence <= 1
                        or isinstance(target_star, bool) or not isinstance(target_star, int) or not 0 <= target_star <= 3
                        or not isinstance(sale_restricted, bool)
                    ):
                        raise RuntimeError("unit_priorities contém evidência inválida ou duplicada.")
                    priority_ids.add(champion_id)
            elif priority_rows or any(lineup_ids.values()):
                raise RuntimeError("Saídas indisponíveis do planner não podem publicar prioridades ou lineup.")

            retired_has_evidence = any(player[field] for field in retired_count_fields) or bool(retired_equipped) or bool(retired_anvils)
            active_has_ownership = bool(player["item_components"] or player["item_inventory"] or player["item_component_counts"] or player["item_inventory_counts"] or equipped or pending_flag or pending_sequence or player["pending_anvil_options"])
            if retired_flag and active_has_ownership:
                raise RuntimeError("Ownership ativo presente após aposentadoria terminal dos itens.")
            if not retired_flag and retired_has_evidence:
                raise RuntimeError("Evidência de aposentadoria presente sem estado terminal.")
        # The pybind handle pins the immutable native value. Its Mapping view
        # materializes semantic fields on demand and defers combat event rows;
        # deepcopy creates an independent Python cache over the same pinned value.
        return value

    @staticmethod
    def _copy_player_decision_sequences(values):
        if not isinstance(values, (list, tuple, np.ndarray)) or len(values) != CppTFTLobbyWrapper.PLAYERS_PER_LOBBY:
            raise RuntimeError("Snapshot nativo sem as oito sequências individuais de decisão esperadas.")
        sequences = []
        for player_id, value in enumerate(values):
            if isinstance(value, (bool, np.bool_)) or not isinstance(value, (int, np.integer)) or value < 0:
                raise RuntimeError(
                    f"Sequência de decisão inválida para o jogador {player_id}: {value!r}."
                )
            sequences.append(int(value))
        return sequences

    def _consume_reset_result(self, result, *, build_identity_envelopes=True, return_observations=True):
        """Synchronize wrapper state; native batches may defer expanded identity envelopes."""
        # Invalidate the previous pair before asking native code for a new
        # snapshot. If reset raises, callers must not reuse old observations'
        # masks or identity as though they belonged to the attempted reset.
        self._last_action_masks = None
        self._last_snapshot_metadata = None
        native_snapshot = result.get("native_state_snapshot")
        if native_snapshot is not None and not isinstance(native_snapshot, Mapping):
            native_snapshot = _NativeSnapshotMapping(native_snapshot)
            result["native_state_snapshot"] = native_snapshot
        self._last_action_masks = self._validate_action_masks_payload(result.get("action_masks"))
        self._last_snapshot_metadata = {
            "engine_instance_id": str(result["engine_instance_id"]),
            "episode_id": int(result["episode_id"]),
            "decision_sequence": int(result["decision_sequence"]),
            "player_decision_sequences": self._copy_player_decision_sequences(result.get("player_decision_sequences")),
            "round": int(result.get("native_state_snapshot", {}).get("round", 0)),
            "stage": 1,
            "snapshot_kind": "reset",
        }
        if build_identity_envelopes:
            self._last_snapshot_metadata["player_identity_envelopes"] = build_player_identity_envelopes(
                self._last_snapshot_metadata
            )
        self._last_snapshot_metadata["native_state_snapshot"] = self._copy_native_state_snapshot(
            result.get("native_state_snapshot"), self._last_snapshot_metadata
        )
        if self._reward_audit_ledger is not None:
            self._reward_audit_ledger.reset(
                self._last_snapshot_metadata["engine_instance_id"],
                self._last_snapshot_metadata["episode_id"],
            )
        if return_observations:
            return np.asarray(result["observations"], dtype=np.float32)
        return None

    def _invalidate_current_snapshot(self):
        """Prevent consumers from reusing masks/metadata after a reset attempt."""
        self._last_action_masks = None
        self._last_snapshot_metadata = None

    def reset(self, seed: int | None = None, *, return_observations: bool = True):
        self._invalidate_current_snapshot()
        return self._consume_reset_result(
            self._engine.reset(seed), return_observations=return_observations,
        )

    def _prepare_batch_step(self, actions):
        """Execute one lobby action batch, optionally gated by a wall-clock preparation timer."""
        if len(actions) != self.PLAYERS_PER_LOBBY:
            raise ValueError(
                f"Esperava {self.PLAYERS_PER_LOBBY} ações; recebi {len(actions)}."
            )

        native_actions = [self._normalize_action(action) for action in actions]
        # Preserve the exact observation snapshot consumed by this action batch.
        # Clear the public cache before stepping so a failed native step cannot
        # accidentally authorize a second decision against stale state.
        # Published metadata is immutable for the lifetime of its decision.
        # Keep a local reference while replacing the wrapper's current snapshot;
        # the previous native payload is already Python-owned and won't be reused
        # or overwritten by the next C++ step.
        source_decision_snapshot = self._last_snapshot_metadata
        self._last_action_masks = None
        self._last_snapshot_metadata = None
        return native_actions, source_decision_snapshot

    def _prepare_batch_step_array(self):
        """Invalidate wrapper-local revision state for a contiguous native action batch."""
        source_decision_snapshot = self._last_snapshot_metadata
        self._last_action_masks = None
        self._last_snapshot_metadata = None
        return source_decision_snapshot

    def _consume_step_result(self, result, source_decision_snapshot):
        native_snapshot = result.get("native_state_snapshot")
        if native_snapshot is not None and not isinstance(native_snapshot, Mapping):
            native_snapshot = _NativeSnapshotMapping(native_snapshot)
            result["native_state_snapshot"] = native_snapshot

        observations = np.asarray(result["observations"], dtype=np.float32)
        rewards = np.asarray(result["rewards"], dtype=np.float32)
        self._last_action_masks = self._validate_action_masks_payload(result.get("action_masks"))
        self._last_snapshot_metadata = {
            "engine_instance_id": str(result["engine_instance_id"]),
            "episode_id": int(result["episode_id"]),
            "decision_sequence": int(result["decision_sequence"]),
            "player_decision_sequences": self._copy_player_decision_sequences(result.get("player_decision_sequences")),
            "round": int(result.get("round", 0)),
            "stage": int(result.get("stage", 1)),
            "snapshot_kind": "step",
        }
        self._last_snapshot_metadata["player_identity_envelopes"] = build_player_identity_envelopes(
            self._last_snapshot_metadata
        )
        self._last_snapshot_metadata["native_state_snapshot"] = self._copy_native_state_snapshot(
            result.get("native_state_snapshot"), self._last_snapshot_metadata
        )
        # Reward component arrays are mandatory for the audit contract. Falling
        # back to the combined reward would fabricate component provenance.
        if not all(key in result for key in (
            "action_rewards", "combat_rewards", "placement_rewards",
            "action_traces", "players",
        )):
            raise RuntimeError(
                "Native StepResult sem os componentes/proveniência exigidos "
                "pelo RewardAuditLedger."
            )
        player_info = result["players"]
        if not isinstance(player_info, (list, tuple)) or len(player_info) != self.PLAYERS_PER_LOBBY:
            raise RuntimeError("Native StepResult deve fornecer os oito estados factuais dos jogadores.")
        action_rewards = np.asarray(result["action_rewards"], dtype=np.float32)
        combat_rewards = np.asarray(result["combat_rewards"], dtype=np.float32)
        placement_rewards = np.asarray(result["placement_rewards"], dtype=np.float32)
        action_traces = result["action_traces"]
        if not isinstance(source_decision_snapshot, Mapping) or not isinstance(
            source_decision_snapshot.get("native_state_snapshot"), Mapping
        ):
            raise RuntimeError(
                "Não há snapshot nativo pré-ação para atribuir consequências factuais."
            )
        # The Engine emits factual outcomes at the action handler boundary.
        # Production must not reconstruct them by diffing generic snapshots.
        action_outcome_events = result.get("action_outcome_events")
        if not isinstance(action_outcome_events, (list, tuple)) or len(action_outcome_events) != self.PLAYERS_PER_LOBBY:
            raise RuntimeError("Native StepResult sem os oito ActionOutcomeEvent esperados.")
        for player_id, event in enumerate(action_outcome_events):
            if not isinstance(event, Mapping):
                raise RuntimeError(f"ActionOutcomeEvent inválido para player_id={player_id}.")
            if (
                event.get("contract_id") != "tft.engine.action-outcome-event"
                or int(event.get("contract_version", 0)) != 1
                or event.get("engine_instance_id") != self._last_snapshot_metadata["engine_instance_id"]
                or int(event.get("episode_id", -1)) != self._last_snapshot_metadata["episode_id"]
                or int(event.get("player_id", -1)) != player_id
                or int(event.get("outcome_player_decision_sequence", -1)) != self._last_snapshot_metadata["player_decision_sequences"][player_id]
            ):
                raise RuntimeError(f"ActionOutcomeEvent sem identidade/sequência alinhada para player_id={player_id}.")
        temporal_events = result.get("temporal_events")
        if not isinstance(temporal_events, (list, tuple)):
            raise RuntimeError("Native StepResult sem o fluxo temporal incremental.")
        previous_temporal_sequence = 0
        temporal_ids = set()
        for event in temporal_events:
            if not isinstance(event, Mapping):
                raise RuntimeError("TemporalEvent nativo inválido.")
            sequence = event.get("global_sequence")
            if (
                event.get("contract_id") != "tft.engine.temporal-event"
                or event.get("contract_version") != 1
                or event.get("engine_instance_id") != self._last_snapshot_metadata["engine_instance_id"]
                or event.get("episode_id") != self._last_snapshot_metadata["episode_id"]
                or not isinstance(event.get("event_id"), str) or not event["event_id"].strip()
                or not isinstance(event.get("event_type"), str) or not event["event_type"].strip()
                or isinstance(sequence, bool) or not isinstance(sequence, int)
                or sequence <= previous_temporal_sequence
                or event.get("scope") not in ("player", "lobby")
                or isinstance(event.get("player_id"), bool)
                or not isinstance(event.get("player_id"), int)
                or (event.get("scope") == "player" and not 0 <= event["player_id"] < self.PLAYERS_PER_LOBBY)
                or (event.get("scope") == "lobby" and event["player_id"] != -1)
                or not isinstance(event.get("delayed"), bool)
            ):
                raise RuntimeError("TemporalEvent possui contrato, identidade ou ordenação inválidos.")
            if event["event_id"] in temporal_ids:
                raise RuntimeError("TemporalEvent duplicado no mesmo StepResult.")
            temporal_ids.add(event["event_id"])
            previous_temporal_sequence = sequence
            if event["delayed"] and event.get("causal_event_id"):
                source_sequence = event.get("source_player_decision_sequence")
                observed_sequence = event.get("observed_player_decision_sequence")
                if (
                    isinstance(source_sequence, bool) or not isinstance(source_sequence, int)
                    or isinstance(observed_sequence, bool) or not isinstance(observed_sequence, int)
                    or source_sequence >= observed_sequence
                ):
                    raise RuntimeError("TemporalEvent atrasado possui referência causal sem sequência válida.")
        retained_snapshot = self._last_snapshot_metadata.get("native_state_snapshot")
        retained_temporal_rows = (
            retained_snapshot.get("temporal_events", [])
            if isinstance(retained_snapshot, Mapping) else []
        )
        retained_temporal_ids = {
            event.get("event_id") for event in retained_temporal_rows
            if isinstance(event, Mapping)
        }
        temporal_complete = bool(
            retained_snapshot.get("temporal_history_complete", True)
            if isinstance(retained_snapshot, Mapping) else True
        )
        for event in temporal_events:
            causal_id = event.get("causal_event_id")
            if causal_id and causal_id not in retained_temporal_ids and temporal_complete:
                raise RuntimeError("TemporalEvent referencia causa ausente do histórico retido da Engine.")
        action_temporal_ids = {
            event["event_id"] for event in temporal_events
            if event.get("event_type") == "action_outcome"
        }
        expected_action_ids = {event["event_id"] for event in action_outcome_events}
        if not expected_action_ids.issubset(action_temporal_ids):
            raise RuntimeError("Temporal history não contém os ActionOutcomeEvent da transição.")
        reward_audit = None
        if self._reward_audit_ledger is not None:
            reward_audit = self._reward_audit_ledger.build_record(
                rewards=rewards,
                action_rewards=action_rewards,
                combat_rewards=combat_rewards,
                placement_rewards=placement_rewards,
                action_traces=action_traces,
                action_outcome_events=action_outcome_events,
                players=player_info,
                decision_snapshot=self._last_snapshot_metadata,
                source_decision_snapshot=source_decision_snapshot,
            )
        action_context = result.get("action_context")
        if not isinstance(action_context, Mapping):
            raise RuntimeError("Native StepResult sem o ActionContext produzido pela Engine.")
        if (
            action_context.get("contract_id") != "tft.engine.action-context"
            or action_context.get("contract_version") != 1
            or action_context.get("engine_instance_id") != self._last_snapshot_metadata["engine_instance_id"]
            or action_context.get("episode_id") != self._last_snapshot_metadata["episode_id"]
            or action_context.get("decision_sequence") != self._last_snapshot_metadata["decision_sequence"]
            or action_context.get("player_decision_sequences") != self._last_snapshot_metadata["player_decision_sequences"]
            or action_context.get("action_traces") is not result.get("action_traces")
            or action_context.get("action_outcome_events") is not action_outcome_events
            or action_context.get("temporal_events") is not temporal_events
        ):
            raise RuntimeError("Native ActionContext diverge do StepResult ou possui identidade incompatível.")
        combat_snapshots = []
        for raw_event in result.get("events", []):
            if not isinstance(raw_event, str) or not raw_event.startswith("COMBAT_SNAPSHOT_V2:"):
                continue
            try:
                combat_snapshot = json.loads(raw_event[len("COMBAT_SNAPSHOT_V2:"):])
            except (TypeError, json.JSONDecodeError) as exc:
                raise RuntimeError("Combat snapshot nativo malformado no StepResult.") from exc
            if not isinstance(combat_snapshot, Mapping):
                raise RuntimeError("Combat snapshot nativo não é um objeto.")
            combat_snapshots.append(dict(combat_snapshot))
        info = {
            "players": player_info,
            "combat_snapshots": combat_snapshots,
            "action_context": action_context,
            "rollout_action_context": result.get("rollout_action_context"),
            "action_traces": action_traces,
            "next_snapshot": copy.deepcopy(self._last_snapshot_metadata),
            "round": int(result.get("round", 0)),
            "stage": int(result.get("stage", 1)),
            "lobby_done": bool(result.get("lobby_done", False)),
            "events": list(result.get("events", [])),
            "action_rewards": action_rewards,
            "combat_rewards": combat_rewards,
            "placement_rewards": placement_rewards,
            "action_outcome_events": action_outcome_events,
            "temporal_events": temporal_events,
        }
        if reward_audit is not None:
            info["reward_audit"] = reward_audit
        return observations, rewards, bool(result.get("lobby_done", False)), info

    def step(self, actions, *, timer_enabled: bool = False, timer_expired: bool = False):
        native_actions, source_snapshot = self._prepare_batch_step(actions)
        try:
            result = self._engine.step(native_actions, bool(timer_enabled), bool(timer_expired))
        except ValueError as error:
            # Native step preflight is atomic. Only attach rejection reports if
            # the Engine confirms no decision sequence advanced.
            try:
                current_sequence = int(self._engine.get_audit_snapshot()["snapshot_sequence"])
                source_sequence = int(source_snapshot["decision_sequence"])
                if current_sequence == source_sequence:
                    preflight_events = self._engine.validate_actions(native_actions)
                    rejected = [event for event in preflight_events if not event.get("preflight_accepted", False)]
                    if rejected:
                        error.action_context = {
                            "contract_id": "tft.engine.action-context",
                            "contract_version": 1,
                            "engine_instance_id": str(preflight_events[0]["engine_instance_id"]),
                            "episode_id": int(preflight_events[0]["episode_id"]),
                            "action_mask_contract_id": "tft.action-masks.packed",
                            "action_mask_contract_version": 1,
                            "events": [dict(event) for event in preflight_events],
                            "rejected": True,
                            "decision_advanced": False,
                        }
                        error.args = (
                            "Native action preflight rejected the entire batch: " + "; ".join(
                                f"player {event['player_id']}: {event.get('status_detail') or event['status_reason']}"
                                for event in rejected
                            ),
                        )
            except Exception:
                # Preserve the original native exception if diagnostics fail.
                pass
            raise
        return self._consume_step_result(result, source_snapshot)

    def adapt_opgg_compositions(self, catalog):
        """Map OP.GG unit keys through the native engine's loaded catalog."""
        import json
        raw = json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
        return json.loads(self._engine.adapt_opgg_compositions_json(raw))

    def get_champion_id_map(self):
        """Return apiName -> internal_id from the catalog loaded by native C++."""
        return dict(self._engine.get_champion_id_map())

    @classmethod
    def _validate_action_masks_payload(cls, masks):
        """Validate the native mask boundary without expanding packed buffers."""
        if not isinstance(masks, np.ndarray):
            raise TypeError("Action masks must arrive as the packed native NumPy carrier.")
        expected = (cls.PLAYERS_PER_LOBBY, cls._PACKED_ACTION_MASK_WIDTH)
        if masks.dtype != np.bool_ or masks.shape != expected:
            raise RuntimeError(
                "Buffer compacto de action masks inválido: "
                f"dtype={masks.dtype}, shape={masks.shape}, esperado bool{expected}."
            )
        masks.flags.writeable = False
        return masks

    def get_action_masks(self):
        """Return detached named masks for Viewer and explicit inspection."""
        if self._last_action_masks is None:
            raise RuntimeError("Execute reset() antes de solicitar action masks.")

        masks = self._copy_action_masks(self._last_action_masks)
        if os.environ.get("TFT_ABLATE_ITEM_ACTIONS") == "1":
            # Evaluation-only ablation: suppress item equip/transfer and craft
            # actions in the detached viewer masks.
            for player_idx, player_masks in enumerate(masks):
                type_mask = player_masks["type_mask"]
                legal_types = np.flatnonzero(type_mask)
                mandatory_anvil_choice = (
                    len(legal_types) == 1 and int(legal_types[0]) == 7
                )
                if not mandatory_anvil_choice:
                    type_mask[7] = False
                    type_mask[8] = False
                if not bool(type_mask.any()):
                    raise RuntimeError(
                        "A ablação de ações de item removeu todas as ações legais "
                        f"do snapshot nativo para o jogador {player_idx}; "
                        "nenhuma ação substituta será inventada."
                    )
                player_masks["type_mask"] = type_mask

        return masks

    def get_packed_action_masks_for_training(self, *, apply_ablation=True):
        """Borrow the native contiguous mask carrier without reconstructing player mappings."""
        if self._last_action_masks is None:
            raise RuntimeError("Execute reset() antes de solicitar action masks.")
        packed = self._last_action_masks
        if not isinstance(packed, np.ndarray):
            raise TypeError("Training action masks must arrive from NativeDecisionBatch as a packed array.")

        expected_shape = (
            self.PLAYERS_PER_LOBBY,
            self._PACKED_ACTION_MASK_WIDTH,
        )
        if packed.dtype != np.bool_ or packed.shape != expected_shape:
            raise RuntimeError(
                "Buffer compacto de action masks inválido: "
                f"dtype={packed.dtype}, shape={packed.shape}, esperado bool{expected_shape}."
            )

        if apply_ablation and os.environ.get("TFT_ABLATE_ITEM_ACTIONS") == "1":
            # The first nine packed values are the type mask. Copy only when
            # this explicit evaluation ablation changes those values.
            packed = packed.copy()
            type_masks = packed[:, :9]
            legal_counts = type_masks.sum(axis=1)
            mandatory_anvil = (legal_counts == 1) & type_masks[:, 7]
            type_masks[:, 7] &= mandatory_anvil
            type_masks[:, 8] = False
            if not type_masks.any(axis=1).all():
                raise RuntimeError(
                    "A ablação de ações de item removeu todas as ações legais "
                    "do snapshot nativo; nenhuma ação substituta será inventada."
                )

        packed.flags.writeable = False
        return packed

    def get_snapshot_metadata(self):
        """Return non-neural metadata for the exact observation/mask snapshot."""
        if self._last_snapshot_metadata is None:
            raise RuntimeError("Execute reset() antes de solicitar snapshot metadata.")
        metadata = self._last_snapshot_metadata
        if "player_identity_envelopes" not in metadata:
            # Native PPO already owns authoritative identities in its typed
            # sidecar. Materialize compatibility envelopes only for callers
            # explicitly requesting the expanded wrapper metadata API.
            metadata = dict(metadata)
            metadata["player_identity_envelopes"] = build_player_identity_envelopes(
                metadata
            )
        return copy.deepcopy(metadata)

    def get_anti_loop_metrics(self):
        return dict(self._engine.get_anti_loop_metrics())


    def close(self):
        if not self._closed:
            if self._owns_engine:
                self._engine.close()
            self._closed = True

    def get_public_state(self):
        """Read-only public lobby snapshot exposed by the native engine."""
        return self._engine.get_public_state()

    def get_composition_diagnostics_jsonl(self):
        return list(self._engine.get_composition_diagnostics_jsonl())

    def clear_composition_diagnostics(self):
        self._engine.clear_composition_diagnostics()

    def get_strategic_direction_pivot_audit_records(self):
        return list(self._engine.get_strategic_direction_pivot_audit_records())

    def clear_strategic_direction_pivot_audit_records(self):
        self._engine.clear_strategic_direction_pivot_audit_records()

    def drain_strategic_direction_pivot_audit_records(self):
        return list(self._engine.drain_strategic_direction_pivot_audit_records())

    def set_strategic_direction_pivot_audit_path(self, path):
        """Enable the in-memory strategic Shadow recorder drained into session SQLite."""
        self._engine.set_strategic_direction_pivot_audit_path(str(path))

    def get_audit_snapshot(self):
        """Read-only board/bench/shop and mask snapshot for the observer."""
        return self._engine.get_audit_snapshot()
