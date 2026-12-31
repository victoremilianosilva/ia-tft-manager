"""Read-only PPO evaluation session, event logging and replay support."""
from __future__ import annotations

import json
import sqlite3
import os
import hashlib
import uuid
import time
from dataclasses import dataclass
from collections.abc import Mapping, Sequence
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import torch

from policy import TFTPolicy, ACTION_DIMS
from unit_intent_comparison import compare_ppo_action_intents
from cpp_lobby_env import CppTFTLobbyWrapper
from viewer.diagnostics_config import (
    configure_viewer_shadow_diagnostics as _configure_viewer_shadow_diagnostics,
    restore_viewer_shadow_diagnostics as _restore_viewer_shadow_diagnostics,
)
from viewer.positioning_comparison import compare_ppo_positioning_action
from viewer.positioning_context import (
    assess_combat_start_threat,
    find_combat_snapshot_for_decision,
)
from viewer.shadow_diagnostics import (
    shadow_evaluator_context_for_decision as _shadow_evaluator_context_for_decision,
    shadow_auxiliary_supervision_for_decision as _shadow_auxiliary_supervision_for_decision,
)
from viewer.player_logs import (
    PlayerJsonLogWriter, _jsonable, _backfill_decision_identity_from_context,
)
from viewer.partitioned_artifacts import read_partitioned_text, read_partitioned_json_document
from viewer.sqlite_store import ViewerSQLiteStore, SQLiteBatchWriter
from checkpoint_contract import (
    validate_checkpoint_lineage_contract,
    validate_native_ppo_input_contract,
)
from reward_contract import validate_reward_checkpoint_contract
from action_contract import (
    validate_action_mask_checkpoint_contract,
    validate_critic_mask_input_checkpoint_contract,
)
from hierarchical_rollout_contract import STRATEGY_CHOICES
from native_ppo_input import MAX_COMPOSITION_CANDIDATES, COMPOSITION_CANDIDATE_FEATURES
from strategic_decision_boundary import (
    STRATEGY_BOUNDARY_INITIAL,
    STRATEGY_BOUNDARY_ENTITY_CHANGE,
    STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE,
    STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY,
    STRATEGY_BOUNDARY_PLAN_REVISION,
    STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD,
    apply_strategy_decision,
    include_plan_revision_boundary,
    build_strategy_context,
    compute_strategy_decision_boundary,
)
from semantic_observation import (
    build_semantic_state_checkpoint_contract,
    catalog_identity,
    project_native_player_state,
    semantic_item_state_tensors,
    validate_semantic_state_checkpoint_contract,
    build_policy_input_dimension_contract,
    SEMANTIC_STATE_CONTRACT_ID,
    SEMANTIC_STATE_CONTRACT_VERSION,
    SEMANTIC_NUMERIC_DIM,
    SEMANTIC_ENTITY_SLOTS,
    SEMANTIC_ENTITY_FEATURES,
    SEMANTIC_GLOBAL_FEATURES,
    SEMANTIC_TRAIT_SLOTS,
)

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "units_gerado.json"
ACTION_NAMES = {
    0: "BUY", 1: "REROLL", 2: "BUY_XP", 3: "MOVE_BENCH",
    4: "MOVE_BOARD", 5: "SELL", 6: "PASS",
    7: "EQUIP_FROM_INVENTORY", 8: "CRAFT_AND_EQUIP",
}



def _unit_intent_audit(actions: torch.Tensor, semantic_state: Mapping[str, Any]) -> tuple[dict, dict]:
    """Serialize PPO action-grounded unit labels and evaluator comparison for Viewer logs."""
    result = compare_ppo_action_intents(actions, semantic_state)
    intent_names = ("keep", "seek", "upgrade", "replace", "hold", "sell_candidate", "unknown")
    predicted = result["predicted_intents"].detach().cpu().tolist()
    evaluator = result["evaluator_intents"].detach().cpu().tolist()
    evaluator_labeled = int(result["evaluator_labeled_count"].item())
    compared = int(result["compared_count"].item())
    matched = int(result["match_count"].item())
    diagnostics = {
        "contract_id": "tft.ppo.action-grounded-unit-intent.v1",
        "source": "ppo_sampled_action_and_native_semantic_state",
        "intent_names": list(intent_names),
        "predicted_by_entity_slot": predicted,
        "evaluator_labels_by_entity_slot": evaluator,
        "predicted_intent_counts": result["predicted_intent_counts"].detach().cpu().tolist(),
    }
    comparison = {
        "contract_id": "tft.ppo.unit-intent-comparison.v1",
        "evaluator_labeled_count": evaluator_labeled,
        "compared_count": compared,
        "match_count": matched,
        "agreement": (matched / compared) if compared else None,
        "confusion_matrix": result["confusion_matrix"].detach().cpu().tolist(),
        "rows": result["comparison_rows"],
    }
    return diagnostics, comparison




def _validate_critic_mask_checkpoint_payload(payload: dict, state_dict: dict) -> None:
    contract = payload.get("critic_mask_input_contract")
    if contract is None:
        raise ValueError("Checkpoint sem critic_mask_input_contract obrigatório.")
    validate_critic_mask_input_checkpoint_contract(contract)
    if not any(key.startswith("critic_mask_encoder.") for key in state_dict):
        raise ValueError("Checkpoint não contém os pesos do Critic mask encoder.")


def _validate_semantic_checkpoint_payload(
    payload: dict, state_dict: dict, catalog_map: dict
) -> None:
    contract = payload.get("semantic_state_contract")
    if contract is None:
        raise ValueError("Checkpoint sem semantic_state_contract obrigatório.")
    validate_semantic_state_checkpoint_contract(contract, catalog_map)
    semantic_keys = {
        key for key in state_dict
        if key.startswith(("semantic_id_embedding.", "semantic_trait_embedding.", "semantic_encoder."))
    }
    expected_keys = {
        "semantic_id_embedding.weight",
        "semantic_trait_embedding.weight",
        "semantic_encoder.0.weight",
        "semantic_encoder.0.bias",
        "semantic_encoder.2.weight",
        "semantic_encoder.2.bias",
    }
    if semantic_keys != expected_keys:
        raise ValueError("Checkpoint deve conter o encoder semântico completo da política nativa.")


def _validate_viewer_checkpoint_payload(
    payload: dict,
    policy_state_dict: dict,
    catalog_map: dict,
    runtime_policy_state_dict: dict,
) -> None:
    if not isinstance(payload, dict):
        raise ValueError("Checkpoint inválido: esperado manifesto PPO nativo.")
    required_fields = (
        "policy",
        "action_mask_contract",
        "critic_mask_input_contract",
        "semantic_state_contract",
        "native_ppo_input_contract",
        "reward_contract",
        "checkpoint_contract",
        "training_run_manifest",
    )
    missing = [field for field in required_fields if field not in payload]
    if missing:
        raise ValueError(
            "Checkpoint não pertence à linhagem PPO nativa; campos ausentes: "
            + ", ".join(missing)
        )
    if not isinstance(policy_state_dict, dict) or not policy_state_dict:
        raise ValueError("Checkpoint não contém um policy state_dict válido.")
    validate_action_mask_checkpoint_contract(payload["action_mask_contract"])
    _validate_critic_mask_checkpoint_payload(payload, policy_state_dict)
    _validate_semantic_checkpoint_payload(payload, policy_state_dict, catalog_map)
    validate_native_ppo_input_contract(payload["native_ppo_input_contract"])
    validate_reward_checkpoint_contract(payload["reward_contract"])
    validate_checkpoint_lineage_contract(
        payload["checkpoint_contract"],
        runtime_policy_state_dict,
        payload["action_mask_contract"],
        payload["critic_mask_input_contract"],
        payload["semantic_state_contract"],
        payload["reward_contract"],
        payload["native_ppo_input_contract"],
    )


def _validate_checkpoint_observation_dimensions(
    payload: dict,
    runtime_observation: np.ndarray,
    runtime_policy: TFTPolicy,
) -> tuple[dict, str, int]:
    """Cross-check Engine carrier, checkpoint declaration and semantic policy shapes."""
    if not isinstance(runtime_observation, np.ndarray) or runtime_observation.ndim != 2:
        raise ValueError(
            "Engine observation carrier must be a rank-2 [player, feature] array; "
            f"received {getattr(runtime_observation, 'shape', None)}."
        )
    if runtime_observation.shape[0] != 8:
        raise ValueError(
            "Engine observation carrier must contain exactly eight player rows; "
            f"received {runtime_observation.shape[0]}."
        )
    runtime_carrier_dim = int(runtime_observation.shape[-1])
    if runtime_carrier_dim != 1:
        raise ValueError(
            "Engine observation carrier is incompatible with native PPO; "
            f"expected one neutral scalar, received {runtime_carrier_dim}."
        )

    run_manifest = payload.get("training_run_manifest")
    if not isinstance(run_manifest, Mapping):
        raise ValueError("Checkpoint sem training_run_manifest; dimensão esperada não pode ser verificada.")
    policy_identity = run_manifest.get("policy")
    if not isinstance(policy_identity, Mapping):
        raise ValueError("Checkpoint training_run_manifest sem policy identity.")
    checkpoint_carrier_dim = policy_identity.get("observation_carrier_dim")
    if type(checkpoint_carrier_dim) is not int:
        raise ValueError(
            "Checkpoint sem policy.observation_carrier_dim explícito; não será inferido nem assumido."
        )
    if checkpoint_carrier_dim != runtime_carrier_dim:
        raise ValueError(
            "Observation carrier incompatível entre checkpoint e Engine: "
            f"checkpoint={checkpoint_carrier_dim}, engine={runtime_carrier_dim}."
        )

    policy_state = payload.get("policy")
    semantic_encoder_weight = (
        policy_state.get("semantic_encoder.0.weight")
        if isinstance(policy_state, Mapping) else None
    )
    if not isinstance(semantic_encoder_weight, torch.Tensor) or semantic_encoder_weight.ndim != 2:
        raise ValueError("Checkpoint sem semantic_encoder.0.weight válido para verificar o input semântico.")
    checkpoint_semantic_encoder_dim = int(semantic_encoder_weight.shape[1])
    runtime_semantic_encoder_dim = int(runtime_policy.semantic_encoder[0].in_features)
    if checkpoint_semantic_encoder_dim != runtime_semantic_encoder_dim:
        raise ValueError(
            "Semantic encoder input incompatível entre checkpoint e runtime: "
            f"checkpoint={checkpoint_semantic_encoder_dim}, runtime={runtime_semantic_encoder_dim}."
        )
    declared_encoder_dim = policy_identity.get("semantic_encoder_input_dim")
    if declared_encoder_dim is not None and declared_encoder_dim != checkpoint_semantic_encoder_dim:
        raise ValueError(
            "training_run_manifest semantic_encoder_input_dim diverge dos pesos do checkpoint."
        )

    dimensions = build_policy_input_dimension_contract(
        runtime_carrier_dim,
        payload.get("semantic_state_contract"),
        runtime_semantic_encoder_dim,
    )
    declared_dimensions = policy_identity.get("input_dimensions")
    if declared_dimensions is not None and declared_dimensions != dimensions:
        raise ValueError(
            "Checkpoint policy input dimensions divergem do contrato semântico e da arquitetura carregada."
        )
    source = (
        "checkpoint_training_run_manifest"
        if declared_dimensions is not None
        else "checkpoint_carrier_identity_plus_versioned_semantic_contract_and_policy_weights"
    )
    return dimensions, source, checkpoint_carrier_dim


def _jsonable(value: Any):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, torch.Tensor):
        return value.detach().cpu().tolist()
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, dict):
        return {str(k): _jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def unit_label(unit: dict | None) -> str:
    if not unit or not unit.get("occupied", True):
        return ""
    name = unit.get("champion_id") or unit.get("apiName") or unit.get("api_name") or "?"
    star = int(unit.get("star", 1) or 1)
    label = f"{name} {'★' * max(1, min(star, 3))}"
    items = unit.get("items") or []
    if items:
        item_names = [str(item) for item in items if str(item).strip()]
        if item_names:
            label += " | Itens: " + ", ".join(item_names)
    return label


def _viewer_composition_candidate_inputs(
    native_player_state: Mapping[str, Any],
    semantic: Mapping[str, Any],
    device: torch.device,
) -> tuple[torch.Tensor, torch.Tensor, list[str | None], str]:
    """Decode only a fresh native candidate sidecar; stale proposals are never policy inputs."""
    features = torch.zeros(
        (1, MAX_COMPOSITION_CANDIDATES, COMPOSITION_CANDIDATE_FEATURES),
        dtype=torch.float32, device=device,
    )
    mask = torch.zeros((1, MAX_COMPOSITION_CANDIDATES), dtype=torch.bool, device=device)
    identities: list[str | None] = [None] * MAX_COMPOSITION_CANDIDATES
    strategic = native_player_state.get("strategic_state")
    strategic = strategic if isinstance(strategic, Mapping) else {}
    raw = strategic.get("composition_candidate_set")
    if raw is None:
        raw = strategic.get("composition_candidate_set_json")
    if isinstance(raw, str):
        try:
            candidate_set = json.loads(raw)
        except (TypeError, ValueError):
            return features, mask, identities, "invalid_json"
    else:
        candidate_set = raw
    if not isinstance(candidate_set, Mapping):
        return features, mask, identities, "unavailable"
    identity = semantic.get("identity")
    identity = identity if isinstance(identity, Mapping) else {}
    provenance = identity.get("strategic_owner_provenance")
    provenance = provenance if isinstance(provenance, Mapping) else {}
    expected_sequence = provenance.get("strategic_context_sequence")
    if (
        candidate_set.get("schema_version") != 1
        or candidate_set.get("match_id") != identity.get("episode_id")
        or candidate_set.get("player_id") != identity.get("player_id")
        or candidate_set.get("round") != identity.get("round")
        or isinstance(expected_sequence, bool)
        or not isinstance(expected_sequence, int)
        or expected_sequence <= 0
        or candidate_set.get("source_sequence") != expected_sequence
        or candidate_set.get("valid") is not True
        or not isinstance(candidate_set.get("options"), list)
    ):
        return features, mask, identities, "stale_or_invalid"
    options = candidate_set["options"]
    if len(options) > MAX_COMPOSITION_CANDIDATES:
        return features, mask, identities, "capacity_exceeded"
    seen_identities = set()
    for option_index, option in enumerate(options):
        if (
            not isinstance(option, Mapping)
            or not isinstance(option.get("composition_identity"), str)
            or not option.get("composition_identity")
            or option.get("composition_identity") in seen_identities
            or not isinstance(option.get("direction"), str)
            or not option.get("direction")
            or not isinstance(option.get("candidate_unit_ids"), list)
            or not option["candidate_unit_ids"]
        ):
            return features, mask, identities, "invalid_option"
        identity_key = option["composition_identity"]
        seen_identities.add(identity_key)
        unit = option.get("anchor_unit")
        unit = unit if isinstance(unit, Mapping) else {}
        try:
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
            row = np.asarray(raw_features, dtype=np.float32)
        except (TypeError, ValueError, OverflowError):
            return features, mask, identities, "invalid_features"
        if row.shape != (COMPOSITION_CANDIDATE_FEATURES,) or not np.isfinite(row).all():
            return features, mask, identities, "invalid_features"
        features[0, option_index] = torch.as_tensor(row, device=device)
        mask[0, option_index] = True
        identities[option_index] = option["composition_identity"]
    return features, mask, identities, "available" if options else "no_options"


def _composition_plan_audit_context(native_player_state: Mapping[str, Any], semantic: Mapping[str, Any]) -> dict:
    """Describe the native-owned plan and the exact semantic features delivered to PPO."""
    strategic = native_player_state.get("strategic_state")
    strategic = strategic if isinstance(strategic, Mapping) else {}
    identity = semantic.get("identity")
    identity = identity if isinstance(identity, Mapping) else {}
    provenance = identity.get("strategic_owner_provenance")
    provenance = provenance if isinstance(provenance, Mapping) else {}
    composition_valid = strategic.get("active_composition_valid") is True
    composition_id = strategic.get("active_composition_id")
    composition_version = strategic.get("active_composition_version")
    composition_available = (
        composition_valid and isinstance(composition_id, str) and bool(composition_id)
        and type(composition_version) is int and composition_version > 0
    )
    target_level = strategic.get("composition_target_level")
    target_valid = strategic.get("composition_target_level_valid") is True
    target_evidence_current = strategic.get("composition_target_level_evidence_current") is True
    target_composition_matches = (
        strategic.get("composition_target_level_composition_id") == composition_id
        and strategic.get("composition_target_level_composition_version") == composition_version
    )
    target_plan_version = strategic.get("composition_target_level_plan_version")
    target_selected_round = strategic.get("composition_target_level_selected_round")
    current_round = identity.get("round")
    target_plan_metadata_valid = (
        type(target_plan_version) is int and target_plan_version > 0
        and type(target_selected_round) is int and target_selected_round > 0
        and (type(current_round) is not int or target_selected_round <= current_round)
        and bool(strategic.get("composition_target_level_reason"))
        and strategic.get("composition_target_level_provenance") == "native.composition-target-level.v1"
    )
    target_available = (
        composition_available and target_valid and target_evidence_current
        and target_composition_matches and target_plan_metadata_valid
        and type(target_level) is int and 1 <= target_level <= 10
    )
    numeric = semantic.get("numeric")
    numeric = numeric if isinstance(numeric, (list, tuple)) else []
    global_values = numeric[:SEMANTIC_GLOBAL_FEATURES]
    # Semantic v9 global layout: active composition at 17, target-level
    # availability/value at 70/71. Keep these offsets aligned with its contract.
    feature_indices = {
        "active_composition_valid": 17,
        "composition_target_level_available": 70,
        "composition_target_level/10": 71,
    }
    def feature(name: str):
        index = feature_indices.get(name)
        try:
            return float(global_values[index]) if index is not None and index < len(global_values) else None
        except (TypeError, ValueError):
            return None
    entity_start = SEMANTIC_GLOBAL_FEATURES
    active_members = 0
    active_core_members = 0
    active_shop_offers = 0
    if len(numeric) >= entity_start + SEMANTIC_ENTITY_SLOTS * SEMANTIC_ENTITY_FEATURES:
        for slot in range(SEMANTIC_ENTITY_SLOTS):
            offset = entity_start + slot * SEMANTIC_ENTITY_FEATURES
            member = int(float(numeric[offset + 6]) > 0.5)
            core_member = int(float(numeric[offset + 7]) > 0.5)
            if slot < 28 + 9:
                active_members += member
                active_core_members += core_member
            else:
                active_shop_offers += member
    target_status = (
        "available" if target_available
        else "stale" if target_valid or (composition_available and not target_evidence_current)
        else "unavailable"
    )
    return {
        "source": "native_strategic_owner_snapshot",
        "selection_owner": "native_strategic_owner",
        "ppo_role": "semantic_conditioning_context",
        "owner_provenance": _jsonable(provenance),
        "composition": {
            "status": "available" if composition_available else "unavailable",
            "identity": composition_id if composition_available else None,
            "version": composition_version if composition_available else None,
            "direction": strategic.get("direction_identity") if strategic.get("direction_valid") is True else None,
        },
        "target_level": {
            "status": target_status,
            "selected": target_level if target_available else None,
            "previous": strategic.get("composition_target_level_previous"),
            "plan_version": strategic.get("composition_target_level_plan_version"),
            "selected_round": strategic.get("composition_target_level_selected_round"),
            "reason": strategic.get("composition_target_level_reason"),
            "revision_reason": strategic.get("composition_target_level_revision_reason"),
            "provenance": strategic.get("composition_target_level_provenance"),
            "evidence_current": target_evidence_current,
            "evidence": _jsonable(strategic.get("composition_target_level_evidence")),
        },
        "policy_delivery": {
            "semantic_contract_id": semantic.get("contract_id"),
            "composition_valid_feature": feature("active_composition_valid"),
            "target_level_available_feature": feature("composition_target_level_available"),
            "target_level_normalized_feature": feature("composition_target_level/10"),
            "active_composition_member_slots": active_members,
            "active_composition_core_slots": active_core_members,
            "active_composition_shop_offer_slots": active_shop_offers,
            "composition_identity_in_policy_input": False,
            "composition_validity_in_semantic_encoder": (
                feature("active_composition_valid") is not None
                and feature("active_composition_valid") > 0.5
            ),
            "composition_membership_in_semantic_encoder": (
                active_members > 0 or active_core_members > 0
            ),
            "target_level_in_semantic_encoder": (
                feature("composition_target_level_available") is not None
                and feature("composition_target_level_available") > 0.5
                and feature("composition_target_level/10") is not None
                and feature("composition_target_level/10") > 0.0
            ),
        },
    }


@dataclass
class ViewerConfig:
    checkpoint: Path
    seed: int = 20261016
    deterministic: bool = True
    # Wall-clock preparation is a viewer-only mode; training stays action-count based.
    use_wall_clock_preparation: bool = True
    preparation_seconds: float = 6.0
    backline_fallback_seconds: float = 5.0


class ViewerSession:
    """Controller that advances the native lobby only on explicit requests."""

    def __init__(self):
        self.lobby: CppTFTLobbyWrapper | None = None
        self.policy: TFTPolicy | None = None
        self.neural_observatory_enabled = False
        self.neural_observatory_sample_every_n_decisions = 1
        self.recurrent_states = torch.zeros((8, 512), dtype=torch.float32)
        self.recurrent_identity_by_player: list[tuple | None] = [None] * 8
        self._reset_strategy_tracking()
        self.champion_id_map: dict[str, int] = {}
        self.semantic_state_contract: dict | None = None
        self.obs: np.ndarray | None = None
        self.masks: list[dict] | None = None
        self.public_state: dict = {}
        self.audit_snapshot: dict = {}
        self.last_actions: list[list[int]] = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        self.last_policy: list[dict] = [{} for _ in range(8)]
        self.last_info: dict = {}
        self.last_rewards = np.zeros(8, dtype=np.float32)
        self.step_count = 0
        self.config: ViewerConfig | None = None
        self.match_id = ""
        self.checkpoint_sha256 = ""
        self.policy_input_dimensions: dict | None = None
        self.policy_input_dimensions_source: str | None = None
        self.checkpoint_observation_carrier_dim: int | None = None
        self.started = False
        self.finished = False
        self._player_log_writer: PlayerJsonLogWriter | None = None
        self._decision_context_writer: SQLiteBatchWriter | None = None
        self._session_event_writer: SQLiteBatchWriter | None = None
        self._sqlite_store: ViewerSQLiteStore | None = None
        self._session_dir: Path | None = None
        self._composition_diagnostics_written = 0
        self._composition_diagnostics_episode_id: int | None = None
        self._strategic_pivot_diagnostics_written = 0
        self._metadata_path: Path | None = None
        self._sequence = 0
        self._rng = torch.Generator(device="cpu")
        self._rng.manual_seed(0)
        self.replay_events: list[dict] = []
        self.live_events: list[dict] = []
        self.replay_mode = False
        self.replay_cursor = 0
        self._preparation_started_at: float | None = None
        self._preparation_round: tuple[int, int] | None = None
        self._passed_players: set[int] = set()
        self._round_action_counts = [0] * 8
        self._non_improving_movement_streak = [0] * 8
        self._backline_fallback_checked = False
        self._termination_recorded = False
        self._termination_status = "not_started"

    def _reset_strategy_tracking(self) -> None:
        self.active_strategies = torch.full((8,), -1, dtype=torch.long)
        self.strategy_age = torch.zeros(8, dtype=torch.long)
        self.strategy_outcome_ema = torch.zeros(8, dtype=torch.float32)
        self.strategy_novelty_accumulator = torch.zeros(8, dtype=torch.float32)
        self.strategy_reference_numeric = torch.zeros((8, SEMANTIC_NUMERIC_DIM), dtype=torch.float32)
        self.strategy_reference_champion_ids = torch.zeros((8, SEMANTIC_ENTITY_SLOTS), dtype=torch.long)
        self.strategy_reference_trait_ids = torch.zeros(
            (8, SEMANTIC_ENTITY_SLOTS, SEMANTIC_TRAIT_SLOTS), dtype=torch.long
        )
        self.active_composition_features = torch.zeros((8, 16), dtype=torch.float32)
        self.active_composition_candidate_identities: list[str | None] = [None] * 8
        self.active_target_levels = torch.full((8,), -1, dtype=torch.long)
        self.active_plan_signatures: list[tuple | None] = [None] * 8

    def _record_termination(self, status: str, reason: str, error: Exception | None = None):
        """Persist the last observed session state without inventing match results."""
        if self._termination_recorded or self._session_dir is None:
            return
        if status not in {"completed", "interrupted", "failed"}:
            raise ValueError(f"Estado terminal inválido: {status}")
        if status == "completed" and reason != "engine_finished":
            raise ValueError("Somente a confirmação do Engine pode concluir uma partida.")
        try:
            snapshot = self._snapshot_for_event() if self.started else {}
        except Exception:
            # Preserve the last state already observed by the Viewer; never let
            # a secondary snapshot failure hide the original engine exception.
            snapshot = {
                "public_state": self.public_state,
                "audit_snapshot": self.audit_snapshot,
            }
        players = (
            snapshot.get("players")
            if isinstance(snapshot, dict) and isinstance(snapshot.get("players"), list)
            else self.public_state.get("players", [])
        )
        alive_player_ids = [
            int(player["player_id"])
            for player in players
            if isinstance(player, dict) and player.get("alive") is True
            and isinstance(player.get("player_id"), int)
        ]
        terminal = {
            "termination_status": status,
            "termination_reason": reason,
            "termination_timestamp": datetime.now(timezone.utc).isoformat(),
            "last_round": self.public_state.get("round"),
            "last_stage": self.public_state.get("stage"),
            "last_step": int(self.step_count),
            "alive_player_ids": alive_player_ids,
            "last_state": _jsonable(snapshot),
        }
        if error is not None:
            terminal["error"] = {
                "type": type(error).__name__,
                "message": str(error),
            }
        if self._sqlite_store is not None:
            self._sqlite_store.set_metadata(terminal)
        self._termination_recorded = True
        self._termination_status = status
        try:
            self._emit("session_terminated", terminal)
        except Exception:
            # The metadata file is the durable termination record; a secondary
            # event-stream write failure must not replace the engine failure.
            pass

    def load_checkpoint(self, checkpoint: str | Path, seed: int, deterministic: bool,
                        output_dir: str | Path, record: bool = True):
        path = Path(checkpoint).expanduser().resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Checkpoint não encontrado: {path}")
        if not CATALOG.is_file():
            raise FileNotFoundError(f"Catálogo de unidades não encontrado: {CATALOG}")
        self.close(reason="session_replaced")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        payload = torch.load(path, map_location="cpu", weights_only=False)
        if not isinstance(payload, dict):
            raise ValueError("Checkpoint inválido: esperado manifesto PPO nativo.")
        state_dict = payload.get("policy")
        # Refresh on viewer load only when the local snapshot is stale (12h by default).
        # A failed network request must not prevent offline inspection or replay.
        __import__("os").environ.setdefault("TFT_OPGG_META_CATALOG", str(ROOT / "data" / "opgg_tft_meta.json"))
        __import__("os").environ.setdefault("TFT_COMPOSITION_INTELLIGENCE_SHADOW", "1")
        if __import__("os").environ.get("TFT_OPGG_DISABLE_REFRESH", "").strip().lower() not in {"1", "true", "yes"}:
            import subprocess
            import sys
            collector = ROOT / "scripts" / "update_opgg_meta_catalog.py"
            if collector.is_file():
                try:
                    command = [sys.executable, str(collector), "--if-stale"]
                    configured_catalog = __import__("os").environ.get("TFT_OPGG_META_CATALOG")
                    if configured_catalog:
                        command.extend(["--output", configured_catalog])
                    result = subprocess.run(
                        command, cwd=str(ROOT), capture_output=True, text=True, timeout=90,
                    )
                    if result.stdout.strip():
                        print(result.stdout.strip())
                    if result.stderr.strip():
                        print(result.stderr.strip())
                except (OSError, subprocess.TimeoutExpired) as exc:
                    print(f"OP.GG meta refresh skipped: {exc}")
        # The native engine reads these flags during construction, not per step.
        previous_diagnostic_env = _configure_viewer_shadow_diagnostics()
        try:
            self.lobby = CppTFTLobbyWrapper(
                seed=int(seed), catalog_path=str(CATALOG), enable_reward_audit=True,
            )
        finally:
            _restore_viewer_shadow_diagnostics(previous_diagnostic_env)
        self.obs = self.lobby.reset(seed=int(seed))
        self.champion_id_map = self.lobby.get_champion_id_map()
        self.semantic_state_contract = (
            build_semantic_state_checkpoint_contract(self.champion_id_map)
        )
        semantic_vocab_size = catalog_identity(self.champion_id_map)["vocab_size"]
        if not isinstance(self.obs, np.ndarray) or self.obs.ndim != 2:
            raise ValueError(
                "CppTFTLobbyWrapper.reset must return a rank-2 [player, carrier] array; "
                f"received {getattr(self.obs, 'shape', None)}."
            )
        current_obs_dim = int(self.obs.shape[-1])
        self.policy = TFTPolicy(
            current_obs_dim,
            ACTION_DIMS,
            semantic_vocab_size=semantic_vocab_size,
        )
        (
            self.policy_input_dimensions,
            self.policy_input_dimensions_source,
            self.checkpoint_observation_carrier_dim,
        ) = _validate_checkpoint_observation_dimensions(payload, self.obs, self.policy)
        _validate_viewer_checkpoint_payload(
            payload,
            state_dict,
            self.champion_id_map,
            self.policy.state_dict(),
        )
        try:
            self.policy.load_state_dict(state_dict, strict=True)
        except RuntimeError as exc:
            raise ValueError(
                f"Checkpoint incompatível com a política PPO nativa atual: {exc}"
            ) from exc
        self.policy.eval()
        for parameter in self.policy.parameters():
            parameter.requires_grad_(False)
        self.recurrent_states = torch.zeros(
            (8, self.policy.recurrent_hidden_size), dtype=torch.float32
        )
        self.recurrent_identity_by_player = [None] * 8
        self._reset_strategy_tracking()
        self._rng.manual_seed(int(seed))
        torch.manual_seed(int(seed))
        self.config = ViewerConfig(path, int(seed), bool(deterministic))
        self._preparation_started_at = None
        self._preparation_round = None
        self._passed_players.clear()
        self._round_action_counts = [0] * 8
        self._non_improving_movement_streak = [0] * 8
        self._backline_fallback_checked = False
        self.checkpoint_sha256 = digest
        self.match_id = str(uuid.uuid4())
        self.masks = self.lobby.get_action_masks()
        self.public_state = self.lobby.get_public_state()
        self._refresh_audit_snapshot()
        self.started = True
        self.finished = False
        self.step_count = 0
        self._termination_recorded = False
        self._termination_status = "running"
        self.last_actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
        self.last_policy = [{} for _ in range(8)]
        self.last_rewards = np.zeros(8, dtype=np.float32)
        self.last_info = {}
        if record:
            out = Path(output_dir).expanduser().resolve()
            out.mkdir(parents=True, exist_ok=True)
            session_dir = out / f"match-{datetime.now().strftime('%Y%m%d-%H%M%S')}-{self.match_id[:8]}"
            session_dir.mkdir(parents=True, exist_ok=False)
            self._session_dir = session_dir
            self._sqlite_store = ViewerSQLiteStore(
                session_dir / "viewer_session.sqlite3", match_id=self.match_id
            )
            self._composition_diagnostics_written = 0
            self._composition_diagnostics_episode_id = None
            self._strategic_pivot_diagnostics_written = 0
            # The native recorder keeps a drainable in-memory queue; Python
            # persists its records into the same SQLite session database.
            self.lobby.set_strategic_direction_pivot_audit_path("memory://sqlite")
            self._persist_composition_diagnostics()
            log_files = [f"player_{player_id + 1}_log.tft" for player_id in range(8)]
            self._sqlite_store.set_metadata({
                "checkpoint_path": str(path),
                "checkpoint_sha256": digest,
                "seed": int(seed),
                "deterministic": bool(deterministic),
                "engine": "cpp",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "termination_status": "running",
                "termination_reason": None,
                "termination_timestamp": None,
                "last_round": int(self.public_state.get("round", 1) or 1),
                "last_stage": int(self.public_state.get("stage", 1) or 1),
                "last_step": 0,
                "last_state": self._snapshot_for_event(),
                "policy_class": "TFTPolicy",
                "observation_dim": current_obs_dim,
                "observation_carrier_dim": current_obs_dim,
                "observation_carrier_shape": list(self.obs.shape),
                "checkpoint_observation_carrier_dim": self.checkpoint_observation_carrier_dim,
                "observation_carrier_dimension_status": "matched",
                "policy_input_dimensions_verified": True,
                "policy_input_dimensions": self.policy_input_dimensions,
                "policy_input_dimensions_source": self.policy_input_dimensions_source,
                "action_dims": list(ACTION_DIMS),
                "log_format": "one UTF-8 .tft timeline per player; structured artifacts in SQLite",
                "composition_diagnostics": {
                    "mode": os.environ.get("TFT_COMPOSITION_DIAGNOSTICS_MODE", "off"),
                    "intelligence_enabled": os.environ.get("TFT_COMPOSITION_INTELLIGENCE_ENABLED") == "1",
                    "storage": "composition_diagnostics table",
                    "schema_version": 3,
                    "correlation_envelope_version": 1,
                    "match_id_source": "ViewerSession.match_id",
                },
                "strategic_direction_pivot_audit": {
                    "storage": "strategic_direction_pivots table",
                    "schema_version": 1,
                    "producer": "TFTEngine UnifiedStrategicShadowRuntime",
                    "shadow_only": True,
                },
                "player_log_files": log_files,
                "decision_context_storage": "decision_context table",
                "artifact_storage": "viewer_session.sqlite3",
                "decision_audit_fields": [
                    "state_before/state_after", "action_masks_before/action_masks_after",
                    "policy_diagnostics", "reward_components", "economic_diagnostics",
                    "unit UUIDs", "strategy/composition snapshots",
                ],
            })
            self._player_log_writer = PlayerJsonLogWriter(
                session_dir,
                match_id=self.match_id,
                checkpoint_sha256=digest,
                seed=int(seed),
                deterministic=bool(deterministic),
                catalog_path=CATALOG,
                initial_snapshot=self._snapshot_for_event(),
                flush_interval_steps=1,
                sqlite_store=self._sqlite_store,
                retain_memory=False,
            )
            self._decision_context_writer = SQLiteBatchWriter(
                self._sqlite_store, "decision_context", batch_size=256
            )
            self._session_event_writer = SQLiteBatchWriter(
                self._sqlite_store, "session_events", batch_size=128
            )
        self._emit("match_started", {
            "checkpoint_sha256": digest, "seed": int(seed),
            "mode": "deterministic" if deterministic else "stochastic",
            "initial_snapshot": self._snapshot_for_event(),
        })
        return self._snapshot_for_event()

    def _refresh_audit_snapshot(self):
        """Attach the latest canonical Shadow diagnostic without enriching native state from StrategyInfo."""
        self.audit_snapshot = self.lobby.get_audit_snapshot()
        metadata_getter = getattr(self.lobby, "get_snapshot_metadata", None)
        metadata = metadata_getter() if callable(metadata_getter) else {}
        engine_episode_id = metadata.get("episode_id") if isinstance(metadata, dict) else None
        if isinstance(engine_episode_id, bool) or not isinstance(engine_episode_id, int):
            engine_episode_id = None
        latest_by_player = {}
        for raw_line in self.lobby.get_composition_diagnostics_jsonl():
            try:
                record = json.loads(str(raw_line))
            except (TypeError, json.JSONDecodeError):
                continue
            if not isinstance(record, dict) or engine_episode_id is None:
                continue
            player_id = record.get("player_id")
            sequence = record.get("sequence")
            round_number = record.get("round")
            native_episode_id = record.get("engine_match_id")
            if any(isinstance(value, bool) or not isinstance(value, int) for value in (
                player_id, sequence, round_number, native_episode_id,
            )):
                continue
            if (
                player_id < 0 or sequence <= 0 or round_number < 1
                or native_episode_id != engine_episode_id
            ):
                continue
            previous = latest_by_player.get(player_id)
            if previous is None or sequence > previous["sequence"]:
                latest_by_player[player_id] = record

        current_round = self.audit_snapshot.get("round")
        current_round = current_round if type(current_round) is int and current_round >= 1 else None
        for player in self.audit_snapshot.get("players", []):
            try:
                player_id = int(player.get("player_id", -1))
            except (TypeError, ValueError):
                continue
            shadow = latest_by_player.get(player_id)
            if shadow is not None:
                stale_reason = None
                if current_round is not None and shadow.get("round") != current_round:
                    stale_reason = "diagnostic_round_does_not_match_current_native_snapshot"

                strategic_state = player.get("strategic_state")
                if stale_reason is None and isinstance(strategic_state, dict):
                    state_episode = strategic_state.get("episode_id")
                    if type(state_episode) is int and state_episode != engine_episode_id:
                        stale_reason = "strategic_owner_episode_mismatch"
                    state_round = strategic_state.get("round")
                    if stale_reason is None and type(state_round) is int and state_round != shadow.get("round"):
                        stale_reason = "strategic_owner_round_mismatch"

                    expected_sequence = strategic_state.get("strategic_context_sequence")
                    comparison = shadow.get("action_evaluator_comparison")
                    resolution = comparison.get("native_action_resolution") if isinstance(comparison, dict) else None
                    identity = resolution.get("identity") if isinstance(resolution, dict) else None
                    source_sequence = identity.get("source_sequence") if isinstance(identity, dict) else None
                    if stale_reason is None and (
                        type(expected_sequence) is not int or expected_sequence <= 0
                        or type(source_sequence) is not int
                        or source_sequence != expected_sequence
                    ):
                        stale_reason = "diagnostic_sequence_does_not_match_current_native_player_state"

                    if stale_reason is None and strategic_state.get("active_composition_valid") is True:
                        if (
                            shadow.get("composition_id") != strategic_state.get("active_composition_id")
                            or shadow.get("composition_version") != strategic_state.get("active_composition_version")
                        ):
                            stale_reason = "diagnostic_composition_identity_does_not_match_current_native_state"

                if stale_reason is not None:
                    shadow = dict(shadow)
                    shadow["stale"] = True
                    shadow["stale_reason"] = stale_reason

            player["shadow_composition"] = (
                shadow if shadow is not None else {
                    "status": "unavailable",
                    "reason": "no_shadow_snapshot_for_player_in_current_episode",
                }
            )
        self._persist_composition_diagnostics()
        self._persist_strategic_pivot_diagnostics()
        return self.audit_snapshot

    def _persist_composition_diagnostics(self):
        if self.lobby is None or self._session_dir is None or self._sqlite_store is None:
            return
        metadata = self.lobby.get_snapshot_metadata()
        episode_id = int(metadata.get("episode_id", -1))
        if episode_id != self._composition_diagnostics_episode_id:
            self._composition_diagnostics_written = 0
            self._composition_diagnostics_episode_id = episode_id
        lines = self.lobby.get_composition_diagnostics_jsonl()
        acknowledge = getattr(self.lobby, "clear_composition_diagnostics", None)
        can_acknowledge = callable(acknowledge)
        pending_lines = lines if can_acknowledge else lines[self._composition_diagnostics_written:]
        if not pending_lines:
            return

        pending_records = []
        for raw_line in pending_lines:
            line = str(raw_line).rstrip("\r\n")
            try:
                record = json.loads(line)
            except (TypeError, json.JSONDecodeError) as exc:
                pending_records.append((
                    {"parse_error": str(exc), "raw_line": line}, line
                ))
                continue
            if not isinstance(record, dict):
                pending_records.append((
                    {"parse_error": "native diagnostic is not a JSON object", "raw_line": line},
                    line,
                ))
                continue
            timestamp_ms = record.get("timestamp_unix_ms")
            timestamp = None
            if isinstance(timestamp_ms, (int, float)) and not isinstance(timestamp_ms, bool):
                try:
                    timestamp = datetime.fromtimestamp(
                        float(timestamp_ms) / 1000.0, tz=timezone.utc
                    ).isoformat()
                except (OverflowError, OSError, ValueError):
                    timestamp = None
            record["match_id"] = self.match_id
            record["correlation"] = {
                "schema_version": 1,
                "match_id": self.match_id,
                "match_id_source": "ViewerSession.match_id",
                "engine_match_id": record.get("engine_match_id"),
                "player_id": record.get("player_id"),
                "round": record.get("round"),
                "timestamp_unix_ms": timestamp_ms,
                "timestamp": timestamp,
                "sequence_id": record.get("sequence"),
                "composition_id": record.get("composition_id"),
                "composition_version": record.get("composition_version"),
                "identity_complete": (
                    type(record.get("player_id")) is int and record.get("player_id") >= 0
                    and type(record.get("round")) is int and record.get("round") >= 1
                    and type(record.get("sequence")) is int and record.get("sequence") > 0
                    and type(record.get("engine_match_id")) is int
                    and record.get("engine_match_id") > 0 and bool(self.match_id)
                ),
                "timestamp_available": timestamp is not None,
            }
            if timestamp is not None:
                record["timestamp"] = timestamp
            pending_records.append((record, None))

        # Native diagnostics are acknowledged only after their complete batch
        # (including malformed-record evidence) has committed to SQLite.
        self._sqlite_store.append_composition_diagnostics_batch(pending_records)
        if can_acknowledge:
            acknowledge()
            self._composition_diagnostics_written = 0
        else:
            self._composition_diagnostics_written = len(lines)

    def _persist_strategic_pivot_diagnostics(self):
        if self.lobby is None or self._sqlite_store is None:
            return
        get_records = getattr(self.lobby, "get_strategic_direction_pivot_audit_records", None)
        clear_records = getattr(
            self.lobby, "clear_strategic_direction_pivot_audit_records", None
        )
        if not callable(get_records) or not callable(clear_records):
            return
        raw_records = get_records()
        records = []
        for raw in raw_records:
            try:
                record = json.loads(str(raw))
            except (TypeError, json.JSONDecodeError) as exc:
                self._sqlite_store.record_persistence_error(
                    "strategic_direction_pivot", str(exc), raw_payload=str(raw)
                )
                continue
            if isinstance(record, dict):
                record["match_id"] = self.match_id
                records.append(record)
        if records:
            self._sqlite_store.append_strategic_pivots(records)
            self._strategic_pivot_diagnostics_written += len(records)
        # Acknowledge native records only after every valid record and any
        # serialization errors have been durably committed to SQLite.
        clear_records()

    def read_player_log_entries(self, player_id: int, *, limit: int = 250) -> list[dict]:
        """Read the latest structured timeline entries from SQLite, with legacy fallback."""
        if self._sqlite_store is not None:
            return self._sqlite_store.read_player_events(player_id, limit=limit)
        if self._session_dir is None:
            return []
        database = self._session_dir / "viewer_session.sqlite3"
        if database.is_file():
            try:
                entries = ViewerSQLiteStore.read_player_events_from_path(
                    database, self.match_id, player_id, limit=limit
                )
                if entries:
                    return entries
            except (OSError, sqlite3.Error, ValueError, TypeError):
                pass
        # Read-only compatibility for historical sessions created before SQLite.
        legacy = self._session_dir / f"player_{player_id + 1}_log.json"
        if legacy.is_file():
            try:
                document = read_partitioned_json_document(legacy)
                return list(document.get("entries", []))[-max(1, int(limit)):]
            except (OSError, ValueError, TypeError):
                pass
        return []

    def _snapshot_for_event(self):
        # Native public/audit snapshots may contain NumPy arrays. Keep the
        # canonical session snapshot JSON-safe before metadata persistence.
        return _jsonable({
            "round": self.public_state.get("round", self.audit_snapshot.get("round", 0)),
            "stage": self.public_state.get("stage", self.audit_snapshot.get("stage", 1)),
            "finished": bool(self.public_state.get("finished", False)),
            "ranking": self.public_state.get("ranking", []),
            "winner_id": self.public_state.get("winner_id"),
            "players": self.public_state.get("players", []),
            "audit_players": self.audit_snapshot.get("players", []),
        })

    def _emit(self, event_type: str, payload: dict):
        self._sequence += 1
        event = {
            "schema_version": 1,
            "match_id": self.match_id,
            "sequence_id": self._sequence,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": self.step_count,
            "round": self.public_state.get("round", 0),
            "stage": self.public_state.get("stage", 1),
            "event_type": event_type,
            "checkpoint_id": self.checkpoint_sha256,
            "payload": _jsonable(payload),
        }
        self.live_events.append(event)
        if self._session_event_writer is not None:
            self._session_event_writer.append(event)
        if len(self.live_events) > 5000:
            del self.live_events[:1000]
        return event

    def _reset_player_recurrent_memory(self, player_id: int) -> None:
        """Clear one seat's GRU state and invalidate its engine/episode owner."""
        self.recurrent_states[player_id].zero_()
        self.recurrent_identity_by_player[player_id] = None

    def _action_for_player(self, player_id: int):
        if self.policy is None or self.obs is None or self.masks is None:
            return [6, 0, 0, 0, 0, 0], {}
        mask = self.masks[player_id]
        obs = torch.as_tensor(self.obs[player_id:player_id + 1], dtype=torch.float32)
        tensor_masks = {}
        for key, value in mask.items():
            try:
                tensor_masks[key] = torch.as_tensor(np.asarray(value), dtype=torch.bool).unsqueeze(0)
            except (ValueError, TypeError):
                continue
        snapshot = self.lobby.get_snapshot_metadata()
        native_snapshot = snapshot.get("native_state_snapshot")
        if not isinstance(native_snapshot, Mapping):
            raise RuntimeError("Viewer requires the native semantic snapshot for PPO inference.")
        native_players = native_snapshot.get("players")
        player_sequences = native_snapshot.get("player_decision_sequences")
        if (
            not isinstance(native_players, Sequence)
            or isinstance(native_players, (str, bytes))
            or len(native_players) != 8
            or not isinstance(player_sequences, Sequence)
            or isinstance(player_sequences, (str, bytes))
            or len(player_sequences) != 8
        ):
            raise RuntimeError("Viewer semantic snapshot is missing aligned player state/sequence rows.")
        semantic_metadata = {
            "engine_instance_id": snapshot.get("engine_instance_id"),
            "episode_id": snapshot.get("episode_id"),
            "decision_sequence": snapshot.get("decision_sequence"),
            "round": snapshot.get("round"),
            "player_decision_sequence": player_sequences[player_id],
            "player_id": player_id,
            "lobby_index": 0,
            "stage": snapshot.get("stage"),
            "round": snapshot.get("round"),
            "native_state_contract_id": native_snapshot.get("contract_id"),
            "native_state_contract_version": native_snapshot.get("contract_version"),
            "native_state_producer": native_snapshot.get("producer"),
            "native_state_source_namespace": native_snapshot.get("source_namespace"),
            "native_player_state": native_players[player_id],
        }
        semantic = project_native_player_state(
            semantic_metadata, self.champion_id_map
        )
        semantic_numeric = torch.as_tensor(
            [semantic["numeric"]], dtype=torch.float32, device=obs.device
        )
        semantic_state = {
            "numeric": semantic_numeric,
            "items": semantic_item_state_tensors(semantic_numeric),
            "champion_ids": torch.as_tensor(
                [semantic["champion_ids"]], dtype=torch.long, device=obs.device
            ),
            "identities": [semantic["identity"]],
            "hashes": [semantic["sha256"]],
            "contract_id": self.semantic_state_contract["contract"]["contract_id"],
            "contract_hash": self.semantic_state_contract["sha256"],
        }
        native_player_state_for_plan = native_players[player_id]
        composition_plan_context = _composition_plan_audit_context(
            native_player_state_for_plan if isinstance(native_player_state_for_plan, Mapping) else {},
            semantic,
        )
        plan_signature = (
            composition_plan_context["composition"].get("identity"),
            composition_plan_context["composition"].get("version"),
            composition_plan_context["target_level"].get("plan_version"),
            composition_plan_context["target_level"].get("selected"),
            composition_plan_context["target_level"].get("status"),
        )
        candidate_features, candidate_mask, candidate_identities, candidate_sidecar_status = (
            _viewer_composition_candidate_inputs(
                native_player_state_for_plan if isinstance(native_player_state_for_plan, Mapping) else {},
                semantic, obs.device,
            )
        )
        identity = (
            snapshot.get("engine_instance_id"),
            snapshot.get("episode_id"),
            int(player_id),
        )
        memory_reset_reason = None
        current_numeric = semantic_state["numeric"].detach()
        current_champion_ids = semantic_state["champion_ids"].detach()
        current_trait_ids = semantic_state["items"]["trait_ids"].detach()
        identity_changed = self.recurrent_identity_by_player[player_id] != identity
        if identity_changed:
            self._reset_player_recurrent_memory(player_id)
            self.active_strategies[player_id] = -1
            self.active_composition_features[player_id].zero_()
            self.active_composition_candidate_identities[player_id] = None
            self.active_target_levels[player_id] = -1
            self.active_plan_signatures[player_id] = None
            self.strategy_age[player_id] = 0
            self.strategy_outcome_ema[player_id] = 0.0
            self.strategy_novelty_accumulator[player_id] = 0.0
            self.strategy_reference_numeric[player_id].copy_(current_numeric[0].detach().cpu())
            self.strategy_reference_champion_ids[player_id].copy_(current_champion_ids[0].detach().cpu())
            self.strategy_reference_trait_ids[player_id].copy_(current_trait_ids[0].detach().cpu())
            memory_reset_reason = "engine_or_episode_identity_changed"
        else:
            previous_reward = float(np.asarray(self.last_rewards, dtype=np.float32).reshape(-1)[player_id])
            self.strategy_outcome_ema[player_id] = (
                0.9 * self.strategy_outcome_ema[player_id]
                + 0.1 * max(-1.0, min(1.0, previous_reward))
            )

        transition_valid = torch.ones(1, dtype=torch.bool, device=obs.device)
        previous_strategies = self.active_strategies[player_id:player_id + 1].to(obs.device)
        novelty_accumulator = self.strategy_novelty_accumulator[player_id:player_id + 1].to(obs.device)
        (
            strategy_decision_valid,
            next_novelty_accumulator,
            strategy_novelty,
            strategy_boundary_reason,
        ) = compute_strategy_decision_boundary(
            transition_valid=transition_valid,
            active_strategies=previous_strategies,
            novelty_accumulator=novelty_accumulator,
            current_numeric=current_numeric.to(obs.device),
            previous_numeric=self.strategy_reference_numeric[player_id:player_id + 1].to(obs.device),
            current_champion_ids=current_champion_ids.to(obs.device),
            previous_champion_ids=self.strategy_reference_champion_ids[player_id:player_id + 1].to(obs.device),
            current_trait_ids=current_trait_ids.to(obs.device),
            previous_trait_ids=self.strategy_reference_trait_ids[player_id:player_id + 1].to(obs.device),
        )
        active_candidate_identity = self.active_composition_candidate_identities[player_id]
        candidate_identity_invalidated = (
            active_candidate_identity is not None
            and active_candidate_identity not in candidate_identities
        )
        if active_candidate_identity is not None and not candidate_identity_invalidated:
            active_candidate_index = candidate_identities.index(active_candidate_identity)
            self.active_composition_features[player_id].copy_(
                candidate_features[0, active_candidate_index].detach().cpu()
            )
        plan_transition = (
            not identity_changed
            and (
                (
                    self.active_plan_signatures[player_id] is not None
                    and self.active_plan_signatures[player_id] != plan_signature
                )
                or candidate_identity_invalidated
            )
        )
        strategy_decision_valid, strategy_boundary_reason = include_plan_revision_boundary(
            strategy_decision_valid,
            strategy_boundary_reason,
            torch.tensor([plan_transition], dtype=torch.bool, device=obs.device),
        )
        if plan_transition:
            self.active_composition_features[player_id].zero_()
            self.active_composition_candidate_identities[player_id] = None
            self.active_target_levels[player_id] = -1
            next_novelty_accumulator.zero_()
        self.active_plan_signatures[player_id] = plan_signature
        strategy_context = build_strategy_context(
            self.strategy_age[player_id:player_id + 1].to(obs.device),
            self.strategy_outcome_ema[player_id:player_id + 1].to(obs.device),
        )
        with torch.inference_mode():
            self.policy._validate_semantic_state_finite(semantic_state, obs)
            semantic_entities = self.policy._semantic_entity_features(semantic_state, obs)
            sample_every = max(1, int(self.neural_observatory_sample_every_n_decisions))
            sample_this_decision = (
                self.neural_observatory_enabled and int(player_sequences[player_id]) % sample_every == 0
            )
            if sample_this_decision:
                encoded_features, neural_trace = self.policy.encode(
                    obs, semantic_state=semantic_state, semantic_entities=semantic_entities,
                    return_diagnostics=True,
                )
            else:
                encoded_features = self.policy.encode(
                    obs, semantic_state=semantic_state, semantic_entities=semantic_entities
                )
                neural_trace = None
            initial_recurrent_state = self.recurrent_states[player_id:player_id + 1].to(obs.device)
            strategy_recurrent_features = self.policy.recurrent_cell(
                encoded_features, initial_recurrent_state
            )
            if neural_trace is not None:
                neural_trace["layers"].append({
                    "name": "recurrent_gru",
                    "values": self.policy._neural_activation_profile(strategy_recurrent_features)[0],
                })
            sampled_strategies = previous_strategies.clone()
            strategy_sample = None
            strategy_logprob = torch.zeros(1, dtype=torch.float32, device=obs.device)
            strategy_entropy = torch.zeros_like(strategy_logprob)
            strategy_masks = torch.zeros(
                (1, len(STRATEGY_CHOICES)), dtype=torch.bool, device=obs.device
            )
            if bool(strategy_decision_valid[0].item()):
                strategy_masks[0] = True
                strategy_sample = self.policy._sample_strategy_actions(
                    strategy_recurrent_features,
                    deterministic=self.config.deterministic,
                    strategy_mask=strategy_masks,
                    compute_entropy=True,
                    previous_strategies=previous_strategies,
                    strategy_context=strategy_context,
                    include_diagnostics=True,
                )
                sampled_strategies = strategy_sample["actions"]
                strategy_logprob = strategy_sample["logprobs"]
                strategy_entropy = strategy_sample["entropy"]
            active_strategies = apply_strategy_decision(
                previous_strategies, sampled_strategies, strategy_decision_valid
            )
            strategy_transition = (
                strategy_decision_valid & previous_strategies.ne(active_strategies)
            )
            active_composition_features = self.active_composition_features[
                player_id:player_id + 1
            ].to(obs.device).clone()
            active_composition_identity = self.active_composition_candidate_identities[player_id]
            composition_decision_valid = (
                strategy_decision_valid & candidate_mask.any(dim=-1)
            )
            composition_actions = torch.full((1,), -1, dtype=torch.long, device=obs.device)
            composition_logprob = torch.zeros(1, dtype=torch.float32, device=obs.device)
            composition_entropy = torch.zeros_like(composition_logprob)
            composition_logits = torch.zeros(
                (1, MAX_COMPOSITION_CANDIDATES), dtype=torch.float32, device=obs.device
            )
            composition_probabilities = torch.zeros_like(composition_logits)
            if bool(composition_decision_valid[0].item()):
                composition_sample = self.policy._sample_composition_actions(
                    strategy_recurrent_features, candidate_features, candidate_mask,
                    active_strategies, deterministic=self.config.deterministic,
                    compute_entropy=True,
                )
                composition_actions = composition_sample["actions"]
                composition_logprob = composition_sample["logprobs"]
                composition_entropy = composition_sample["entropy"]
                composition_logits = composition_sample["logits"]
                composition_probabilities = composition_sample["probabilities"]
                selected_composition_index = int(composition_actions[0].item())
                active_composition_features[0] = candidate_features[0, selected_composition_index]
                active_composition_identity = candidate_identities[selected_composition_index]

            target_level_candidate_features, target_level_candidate_mask = (
                self.policy._target_level_candidate_features(semantic_state)
            )
            target_level_decision_valid = (
                strategy_decision_valid & target_level_candidate_mask.any(dim=-1)
            )
            active_target_levels = self.active_target_levels[
                player_id:player_id + 1
            ].to(obs.device).clone()
            target_level_actions = torch.full((1,), -1, dtype=torch.long, device=obs.device)
            target_level_logprob = torch.zeros(1, dtype=torch.float32, device=obs.device)
            target_level_entropy = torch.zeros_like(target_level_logprob)
            target_level_logits = torch.zeros((1, 10), dtype=torch.float32, device=obs.device)
            target_level_probabilities = torch.zeros_like(target_level_logits)
            target_level_masks = torch.zeros((1, 10), dtype=torch.bool, device=obs.device)
            if bool(target_level_decision_valid[0].item()):
                target_level_sample = self.policy._sample_target_level_actions(
                    strategy_recurrent_features, semantic_state, active_strategies,
                    deterministic=self.config.deterministic,
                    compute_entropy=True,
                    active_composition_features=active_composition_features,
                )
                target_level_actions = target_level_sample["actions"]
                target_level_logprob = target_level_sample["logprobs"]
                target_level_entropy = target_level_sample["entropy"]
                target_level_logits = target_level_sample["logits"]
                target_level_probabilities = target_level_sample["probabilities"]
                target_level_masks = target_level_sample["masks"]
                active_target_levels = target_level_actions.clone()

            (
                actions, logprob, entropy, value, diagnostics, next_recurrent_state
            ) = self.policy._get_action_and_value_impl(
                obs,
                masks=tensor_masks,
                deterministic=self.config.deterministic,
                semantic_state=semantic_state,
                collect_diagnostics=True,
                compute_entropy=True,
                recurrent_features=strategy_recurrent_features,
                semantic_state_finite_validated=True,
                active_strategies=active_strategies,
                active_composition_features=active_composition_features,
                active_target_levels=active_target_levels,
                semantic_entities=semantic_entities,
                return_recurrent_state=True,
            )
        self.recurrent_states[player_id].copy_(next_recurrent_state[0].detach().cpu())
        self.recurrent_identity_by_player[player_id] = identity
        self.active_strategies[player_id] = active_strategies[0].detach().cpu()
        self.active_composition_features[player_id].copy_(
            active_composition_features[0].detach().cpu()
        )
        self.active_composition_candidate_identities[player_id] = active_composition_identity
        self.active_target_levels[player_id] = active_target_levels[0].detach().cpu()
        self.strategy_novelty_accumulator[player_id] = next_novelty_accumulator[0].detach().cpu()
        self.strategy_age[player_id] = (
            0 if bool(strategy_transition[0].item())
            else int(self.strategy_age[player_id].item()) + 1
        )
        self.strategy_reference_numeric[player_id].copy_(current_numeric[0].detach().cpu())
        self.strategy_reference_champion_ids[player_id].copy_(current_champion_ids[0].detach().cpu())
        self.strategy_reference_trait_ids[player_id].copy_(current_trait_ids[0].detach().cpu())
        action = [int(x) for x in actions[0].detach().cpu().tolist()]
        previous_strategy_id = int(previous_strategies[0].item())
        sampled_strategy_id = (
            int(sampled_strategies[0].item())
            if bool(strategy_decision_valid[0].item()) else None
        )
        active_strategy_id = int(active_strategies[0].item())
        strategy_reason_names = {
            STRATEGY_BOUNDARY_INITIAL: "initial_identity",
            STRATEGY_BOUNDARY_ENTITY_CHANGE: "entity_or_trait_change",
            STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE: "urgent_numeric_change",
            STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY: "accumulated_novelty",
            STRATEGY_BOUNDARY_PLAN_REVISION: "native_plan_revision",
            STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD: "gold_investment_review",
        }
        composition_decision_valid_value = bool(composition_decision_valid[0].item())
        composition_decision = {
            "decision_valid": composition_decision_valid_value,
            "sidecar_status": candidate_sidecar_status,
            "candidate_count": int(candidate_mask.sum().item()),
            "candidate_identities": [value for value in candidate_identities if value is not None],
            "selected_index": int(composition_actions[0].item()) if composition_decision_valid_value else None,
            "selected_identity": active_composition_identity if composition_decision_valid_value else None,
            "active_identity": active_composition_identity,
            "log_probability": float(composition_logprob[0].item()),
            "entropy": float(composition_entropy[0].item()),
            "mask": candidate_mask[0].detach().cpu().tolist() if composition_decision_valid_value else None,
            "logits": composition_logits[0].detach().cpu().tolist() if composition_decision_valid_value else None,
            "probabilities": composition_probabilities[0].detach().cpu().tolist() if composition_decision_valid_value else None,
            "candidate_features": candidate_features[0].detach().cpu().tolist() if composition_decision_valid_value else None,
            "conditioning_active": bool(active_composition_features.abs().sum().item() > 0),
            "source": "fresh_native_composition_candidate_sidecar",
        }
        target_level_decision_valid_value = bool(target_level_decision_valid[0].item())
        target_level_decision = {
            "decision_valid": target_level_decision_valid_value,
            "selected_level": int(target_level_actions[0].item()) if target_level_decision_valid_value else None,
            "active_level": int(active_target_levels[0].item()) if int(active_target_levels[0].item()) >= 1 else None,
            "native_planner_target_level": composition_plan_context["target_level"].get("selected"),
            "legal_levels": [
                index + 1 for index, allowed in enumerate(target_level_candidate_mask[0].detach().cpu().tolist())
                if allowed
            ],
            "log_probability": float(target_level_logprob[0].item()),
            "entropy": float(target_level_entropy[0].item()),
            "mask": target_level_masks[0].detach().cpu().tolist() if target_level_decision_valid_value else None,
            "logits": target_level_logits[0].detach().cpu().tolist() if target_level_decision_valid_value else None,
            "probabilities": target_level_probabilities[0].detach().cpu().tolist() if target_level_decision_valid_value else None,
            "candidate_features": target_level_candidate_features[0].detach().cpu().tolist() if target_level_decision_valid_value else None,
            "conditioned_on_composition": active_composition_identity,
            "source": "ppo_target_level_candidate_policy",
        }
        strategy_decision = {
            "audit_contract_id": "tft.viewer.strategy-provenance.v1",
            "selection_status": (
                "selected_new" if bool(strategy_decision_valid[0].item()) and strategy_sample is not None
                else "retained_previous" if previous_strategy_id >= 0
                else "reset_without_prior_strategy" if memory_reset_reason
                else "inconclusive"
            ),
            "head_identity": {
                "engine_instance_id": snapshot.get("engine_instance_id"),
                "episode_id": snapshot.get("episode_id"),
                "player_id": int(player_id),
                "round": snapshot.get("round"),
                "decision_sequence": snapshot.get("decision_sequence"),
                "player_decision_sequence": player_sequences[player_id],
            },
            "strategy_context_evidence": {
                "status": "available" if bool(torch.isfinite(strategy_context).all().item()) else "invalid",
                "source": "viewer_strategy_age_and_reward_ema",
                "feature_names": ["normalized_strategy_age", "recent_reward_ema"],
                "features": [float(value) for value in strategy_context[0].detach().cpu().tolist()],
                "validity": {
                    "age": int(self.strategy_age[player_id].item()) >= 0,
                    "outcome_ema": bool(np.isfinite(float(self.strategy_outcome_ema[player_id].item()))),
                },
                "novelty": float(strategy_novelty[0].item()),
                "plan_transition": bool(plan_transition),
            },
            "recurrent_input_state_norm": float(initial_recurrent_state[0].norm().item()),
            "strategy_recurrent_features_norm": float(strategy_recurrent_features[0].norm().item()),
            "recurrent_state_hidden_size": int(initial_recurrent_state.shape[-1]),
            "decision_valid": bool(strategy_decision_valid[0].item()),
            "boundary": bool(strategy_decision_valid[0].item()),
            "boundary_reason": strategy_reason_names.get(int(strategy_boundary_reason[0].item()), "none"),
            "boundary_reason_code": int(strategy_boundary_reason[0].item()),
            "previous_strategy_id": previous_strategy_id,
            "previous_strategy": STRATEGY_CHOICES[previous_strategy_id] if 0 <= previous_strategy_id < len(STRATEGY_CHOICES) else None,
            "sampled_strategy_id": sampled_strategy_id,
            "sampled_strategy": STRATEGY_CHOICES[sampled_strategy_id] if sampled_strategy_id is not None and 0 <= sampled_strategy_id < len(STRATEGY_CHOICES) else None,
            "active_strategy_id": active_strategy_id,
            "active_strategy": STRATEGY_CHOICES[active_strategy_id] if 0 <= active_strategy_id < len(STRATEGY_CHOICES) else None,
            "transition": bool(strategy_transition[0].item()),
            "strategy_log_probability": float(strategy_logprob[0].item()),
            "strategy_entropy": float(strategy_entropy[0].item()),
            # Decision-time diagnostics are copied only at strategy boundaries.
            # This is Viewer persistence, not training-loop instrumentation.
            "strategy_logits": (
                strategy_sample["logits"][0].detach().cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_probabilities": (
                strategy_sample["probabilities"][0].detach().cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_mask": (
                strategy_sample["masks"][0].detach().cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_pre_mask_logits": (
                strategy_sample["pre_mask_logits"][0].cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_head_input_contract": (
                "tft.ppo.strategy-head-input.v1"
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_head_input": (
                strategy_sample["head_input"][0].cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_recurrent_features": (
                strategy_sample["recurrent_features"][0].cpu().tolist()
                if isinstance(strategy_sample, Mapping) else None
            ),
            "strategy_previous_id_input": (
                int(strategy_sample["previous_strategies"][0].item())
                if isinstance(strategy_sample, Mapping)
                and isinstance(strategy_sample.get("previous_strategies"), torch.Tensor)
                else previous_strategy_id
            ),
            "sampling_status": (
                "sampled_at_boundary"
                if bool(strategy_decision_valid[0].item())
                else "retained_previous_strategy"
            ),
            "strategy_context": [float(value) for value in strategy_context[0].detach().cpu().tolist()],
            "age_before_decision": max(0, int(self.strategy_age[player_id].item()) - (0 if bool(strategy_transition[0].item()) else 1)),
            "outcome_ema": float(self.strategy_outcome_ema[player_id].item()),
            "novelty": float(strategy_novelty[0].item()),
            "action_policy_conditioning": (
                active_strategy_id >= 0
                or bool(active_composition_features.abs().sum().item() > 0)
                or int(active_target_levels[0].item()) >= 1
            ),
            "plan_transition": bool(plan_transition),
            "composition_decision": composition_decision,
            "target_level_decision": target_level_decision,
        }
        # Match the Trainer's 10-step diagnostic cadence; do not add a device-to-host
        # synchronization to every Viewer decision.
        intent_audit_sampled = self.step_count % 10 == 0
        if intent_audit_sampled:
            unit_intent_diagnostics, unit_intent_comparison = _unit_intent_audit(
                actions, semantic_state
            )
        else:
            unit_intent_diagnostics = None
            unit_intent_comparison = None
        composition_plan_context["ppo_policy_decisions"] = {
            "composition": composition_decision,
            "target_level": target_level_decision,
        }
        hierarchical_heads = []
        if neural_trace is not None:
            if isinstance(strategy_sample, Mapping):
                hierarchical_heads.append({
                    "name": "strategy",
                    "probabilities": strategy_sample["probabilities"][0].detach().cpu().tolist(),
                    "selected": int(strategy_sample["actions"][0].item()),
                })
            if composition_decision_valid_value:
                hierarchical_heads.append({
                    "name": "composition",
                    "probabilities": composition_probabilities[0].detach().cpu().tolist(),
                    "selected": int(composition_actions[0].item()),
                })
            if target_level_decision_valid_value:
                hierarchical_heads.append({
                    "name": "target_level",
                    "probabilities": target_level_probabilities[0].detach().cpu().tolist(),
                    "selected": int(target_level_actions[0].item()),
                })
        diag = {
            "strategy_decision": strategy_decision,
            "composition_decision": composition_decision,
            "target_level_decision": target_level_decision,
            "composition_plan_context": composition_plan_context,
            "unit_intent_audit_sampled": intent_audit_sampled,
            "unit_intent_diagnostics": unit_intent_diagnostics,
            "unit_intent_comparison": unit_intent_comparison,
            "action_name": ACTION_NAMES.get(action[0], f"UNKNOWN_{action[0]}"),
            "action": action,
            "log_probability": float(logprob[0].item()),
            "entropy": float(entropy[0].item()),
            "value_estimate": float(value[0].item()),
            "distributions": diagnostics[0],
            "decision_sequence": snapshot.get("decision_sequence"),
            "player_decision_sequence": player_sequences[player_id],
            "round": snapshot.get("round"),
            "engine_match_id": snapshot.get("episode_id"),
            "episode_id": snapshot.get("episode_id"),
            "engine_instance_id": snapshot.get("engine_instance_id"),
            "policy_memory_contract": "tft.ppo.gru-memory.v1",
            "policy_memory_state_norm": float(next_recurrent_state[0].norm().item()),
            "policy_memory_reset_reason": memory_reset_reason,
        }
        if self.neural_observatory_enabled and neural_trace is None:
            diag["neural_trace_status"] = "sampled_out"
        if neural_trace is not None:
            diag["neural_trace"] = {
                "captured_at_unix": time.time(),
                **neural_trace,
                "action_heads": [
                    {
                        "name": item.get("head"),
                        "probabilities": item.get("probabilities", []),
                        "selected": item.get("selected"),
                    }
                    for item in diagnostics[0]
                ],
                "hierarchical_heads": hierarchical_heads,
                "selected_action": ACTION_NAMES.get(action[0], f"UNKNOWN_{action[0]}"),
                "value_estimate": float(value[0].item()),
            }
        viewer_players = self.audit_snapshot.get("players", []) if isinstance(self.audit_snapshot, dict) else []
        viewer_only_player_context = next(
            (
                player for player in viewer_players
                if isinstance(player, dict) and int(player.get("player_id", -1)) == player_id
            ),
            None,
        )
        shadow_composition = (
            viewer_only_player_context.get("shadow_composition")
            if isinstance(viewer_only_player_context, Mapping) else None
        )
        if isinstance(shadow_composition, Mapping):
            diag["composition_id"] = shadow_composition.get("composition_id")
            diag["composition_version"] = shadow_composition.get("composition_version")
        native_player_state_for_positioning = native_players[player_id]
        native_strategic_state = (
            native_player_state_for_positioning.get("strategic_state")
            if isinstance(native_player_state_for_positioning, Mapping) else {}
        )
        if not isinstance(native_strategic_state, Mapping):
            native_strategic_state = {}
        diag["positioning_policy_comparison"] = compare_ppo_positioning_action(
            action,
            {
                "engine_match_id": snapshot.get("episode_id"),
                "player_id": player_id,
                "round": native_strategic_state.get("round", snapshot.get("round")),
                "strategic_context_sequence": native_strategic_state.get("strategic_context_sequence"),
                "composition_id": native_strategic_state.get("active_composition_id"),
                "composition_version": native_strategic_state.get("active_composition_version"),
            },
            shadow_composition if isinstance(shadow_composition, Mapping) else None,
        )
        if self._decision_context_writer is not None:
            semantic_items = {
                key: _jsonable(value)
                for key, value in semantic_state["items"].items()
            }
            shared_native_metadata = {
                key: value for key, value in native_snapshot.items()
                if key not in {"players", "player_decision_sequences"}
            }
            native_player_state = native_players[player_id]
            native_projection_fields = {
                key: value for key, value in native_player_state.items()
                if any(token in str(key).casefold() for token in ("future", "projection", "horizon", "opportunity"))
            } if isinstance(native_player_state, dict) else {}
            shadow_evaluator_context = _shadow_evaluator_context_for_decision(
                viewer_only_player_context
            )
            shadow_auxiliary_supervision = _shadow_auxiliary_supervision_for_decision(
                shadow_evaluator_context
            )
            decision_context_record = {
                "schema_version": 1,
                "record_type": "policy_decision_context",
                "match_id": self.match_id,
                "checkpoint_sha256": self.checkpoint_sha256,
                "policy_class": type(self.policy).__name__,
                "policy_observation_dim": int(obs.shape[-1]),
                "policy_observation_carrier_dim": int(obs.shape[-1]),
                "policy_observation_carrier_shape": list(obs.shape),
                "policy_semantic_numeric_shape": list(semantic_numeric.shape),
                "policy_semantic_contract_id": SEMANTIC_STATE_CONTRACT_ID,
                "policy_semantic_contract_version": SEMANTIC_STATE_CONTRACT_VERSION,
                "policy_semantic_numeric_dim": SEMANTIC_NUMERIC_DIM,
                "policy_semantic_entity_slots": SEMANTIC_ENTITY_SLOTS,
                "policy_semantic_trait_slots": SEMANTIC_TRAIT_SLOTS,
                "policy_semantic_encoder_input_dim": int(self.policy.semantic_encoder[0].in_features),
                "policy_action_dims": list(ACTION_DIMS),
                "policy_memory": {
                    "contract_id": "tft.ppo.gru-memory.v1",
                    "version": 1,
                    "hidden_size": int(self.policy.recurrent_hidden_size),
                    "state_scope": "engine-episode-player",
                    "state_input_norm": float(initial_recurrent_state[0].norm().item()),
                    "state_output_norm": float(next_recurrent_state[0].norm().item()),
                    "reset_reason": memory_reset_reason,
                    "strategy_head_input_is_exact_recurrent_projection": True,
                },
                "deterministic": bool(self.config.deterministic),
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "player_id": int(player_id),
                "decision_sequence": snapshot.get("decision_sequence"),
                "player_decision_sequence": player_sequences[player_id],
                "composition_id": (
                    shadow_composition.get("composition_id")
                    if isinstance(shadow_composition, Mapping) else None
                ),
                "composition_version": (
                    shadow_composition.get("composition_version")
                    if isinstance(shadow_composition, Mapping) else None
                ),
                "episode_id": snapshot.get("episode_id"),
                "engine_match_id": snapshot.get("episode_id"),
                "engine_instance_id": snapshot.get("engine_instance_id"),
                "stage": snapshot.get("stage"),
                "round": snapshot.get("round"),
                "player_round": (
                    (native_player_state.get("strategic_state") or {}).get("round")
                    if isinstance(native_player_state, Mapping) else None
                ),
                "native_snapshot": _jsonable(shared_native_metadata),
                "native_player_state": _jsonable(native_player_state),
                "composition_plan_context": _jsonable(composition_plan_context),
                "ppo_strategy_decision": _jsonable(strategy_decision),
                "future_projection_delivery": {
                    "status": "provided" if native_projection_fields else "not_provided",
                    "source": "native_player_state" if native_projection_fields else None,
                    "fields": _jsonable(native_projection_fields),
                },
                "evaluator_input_delivery": {
                    "status": (
                        "delivered"
                        if isinstance(semantic_state, Mapping) and semantic_state.get("contract_id")
                        else "unavailable"
                    ),
                    "source": "native_player_state",
                    "native_state_contract_id": (
                        native_snapshot.get("contract_id")
                        if isinstance(native_snapshot, Mapping) else None
                    ),
                    "semantic_policy_contract_id": (
                        semantic_state.get("contract_id")
                        if isinstance(semantic_state, Mapping) else None
                    ),
                    "raw_data_domains": [
                        "economy_and_progression",
                        "board_bench_shop_and_unit_identity",
                        "items_inventory_and_target_fit",
                        "active_composition_and_core_units",
                        "strategic_direction_and_pivot_references",
                        "unit_priorities_and_opportunity_costs",
                        "lineup_selection_entry_exit_and_deferred_units",
                        "board_quality_and_positioning_evidence",
                    ],
                    "recommendation_output_passed_to_policy": False,
                },
                "evaluator_input_delivery": {
                    "status": "delivered" if semantic_state.get("contract_id") else "unavailable",
                    "source": "native_player_state",
                    "native_state_contract_id": native_snapshot.get("contract_id"),
                    "semantic_policy_contract_id": semantic_state.get("contract_id"),
                    "raw_data_domains": [
                        "economy_and_progression",
                        "board_bench_shop_and_unit_identity",
                        "items_inventory_and_target_fit",
                        "active_composition_and_core_units",
                        "strategic_direction_and_pivot_references",
                        "unit_priorities_and_opportunity_costs",
                        "lineup_selection_entry_exit_and_deferred_units",
                        "board_quality_and_positioning_evidence",
                    ],
                    "recommendation_output_passed_to_policy": False,
                },
                "viewer_only_context_not_passed_to_policy": _jsonable(viewer_only_player_context),
                "shadow_evaluator_at_decision": _jsonable(shadow_evaluator_context),
                "shadow_auxiliary_supervision": _jsonable(shadow_auxiliary_supervision),
                "native_provenance": {
                    "contract_id": native_snapshot.get("contract_id"),
                    "contract_version": native_snapshot.get("contract_version"),
                    "producer": native_snapshot.get("producer"),
                    "source_namespace": native_snapshot.get("source_namespace"),
                },
                "policy_input": {
                    "observation": _jsonable(obs),
                    "action_masks": _jsonable(tensor_masks),
                    "semantic_state": {
                        "numeric": _jsonable(semantic_state["numeric"]),
                        "items": semantic_items,
                        "champion_ids": _jsonable(semantic_state["champion_ids"]),
                        "identities": _jsonable(semantic_state["identities"]),
                        "hashes": _jsonable(semantic_state["hashes"]),
                        "contract_id": semantic_state["contract_id"],
                        "contract_hash": semantic_state["contract_hash"],
                    },
                    "hierarchical": {
                        "previous_strategy_id": previous_strategy_id,
                        "active_strategy_id": active_strategy_id,
                        "strategy_context": _jsonable(strategy_context),
                        "strategy_boundary": bool(strategy_decision_valid[0].item()),
                    },
                },
                "policy_output": _jsonable(diag),
            }
            diag["_decision_context_record"] = decision_context_record
        return action, diag

    def _backline_fallback_action(self, player_id: int) -> list[int] | None:
        """Return a legal bench-to-backline move when a level slot is still unused."""
        audit_players = self.audit_snapshot.get("players", [])
        audit = next(
            (p for p in audit_players if int(p.get("player_id", -1)) == player_id),
            {},
        )
        board = audit.get("board", [])
        bench = audit.get("bench", [])

        def occupied(unit):
            return bool(unit and unit.get("occupied", False))

        board_count = sum(1 for unit in board if occupied(unit))
        level = max(1, int(audit.get("level", 1) or 1))
        capacity = min(level, 28)
        if board_count >= capacity:
            return None

        # TFT board rows are row-major; slots 21..27 form the backline (row 4).
        vacant_backline = [
            slot for slot in range(21, 28)
            if slot < len(board) and not occupied(board[slot])
        ]
        bench_sources = [
            slot for slot, unit in enumerate(bench) if occupied(unit)
        ]
        if not vacant_backline or not bench_sources:
            return None

        # Prefer a move still allowed by the native masks, including AntiLoop.
        player_masks = (
            self.masks[player_id]
            if getattr(self, "masks", None) is not None
            and player_id < len(self.masks)
            else {}
        )
        type_mask = player_masks.get("type_mask")
        if type_mask is not None and (
            len(type_mask) <= 3 or int(type_mask[3]) != 1
        ):
            return None
        conditioned_targets = player_masks.get("bench_to_board_target_masks")
        for source in bench_sources:
            for target in vacant_backline:
                if conditioned_targets is not None:
                    if source >= len(conditioned_targets) or target >= len(conditioned_targets[source]):
                        continue
                    if int(conditioned_targets[source][target]) != 1:
                        continue
                return [3, 0, source, target, 0, 0]
        return None

    def step(self):
        if not self.started or self.lobby is None:
            raise RuntimeError("Carregue um checkpoint antes de avançar.")
        if self.finished:
            return self._snapshot_for_event()

        # Wall-clock waiting is explicitly a viewer option. Normal training uses
        # the native engine's 10-action barrier and never waits for real seconds.
        wall_clock_enabled = bool(
            self.config is not None and self.config.use_wall_clock_preparation
        )
        if wall_clock_enabled:
            round_key = (
                int(self.public_state.get("round", 1) or 1),
                int(self.public_state.get("stage", 1) or 1),
            )
            if self._preparation_round != round_key or self._preparation_started_at is None:
                self._preparation_round = round_key
                self._preparation_started_at = time.monotonic()
                self._passed_players.clear()
                self._round_action_counts = [0] * 8
                self._non_improving_movement_streak = [0] * 8
                self._backline_fallback_checked = False

        before = self._snapshot_for_event()
        # Preserve the exact masks presented to the policy before the native step.
        action_masks_before = self.masks
        actions, diagnostics = [], []
        for player_id in range(8):
            player_state = self.public_state.get("players", [])
            player = next((p for p in player_state if int(p.get("player_id", -1)) == player_id), {})
            if not player.get("alive", True):
                self._reset_player_recurrent_memory(player_id)
                self.active_strategies[player_id] = -1
                self.strategy_age[player_id] = 0
                self.strategy_outcome_ema[player_id] = 0.0
                self.strategy_novelty_accumulator[player_id] = 0.0
                actions.append([6, 0, 0, 0, 0, 0])
                diagnostics.append({"action_name": "PASS", "action": [6, 0, 0, 0, 0, 0], "status": "eliminated_seat"})
            elif self.config.deterministic and self._non_improving_movement_streak[player_id] >= 2:
                action = [6, 0, 0, 0, 0, 0]
                actions.append(action)
                diagnostics.append({
                    "action_name": "PASS", "action": action,
                    "status": "no_positive_movement_reward",
                })
                if wall_clock_enabled:
                    self._passed_players.add(player_id)
            elif wall_clock_enabled and (
                player_id in self._passed_players or self._round_action_counts[player_id] >= 10
            ):
                action = [6, 0, 0, 0, 0, 0]
                actions.append(action)
                status = (
                    "viewer_action_limit_reached"
                    if self._round_action_counts[player_id] >= 10
                    else "waiting_for_preparation_deadline"
                )
                diagnostics.append({"action_name": "PASS", "action": action, "status": status})
                self._passed_players.add(player_id)
            else:
                action, diag = self._action_for_player(player_id)
                actions.append(action)
                diagnostics.append(diag)
                if wall_clock_enabled:
                    self._round_action_counts[player_id] += 1
                    if action[0] == 6:
                        self._passed_players.add(player_id)
        self._emit("decision_batch", {
            "before": before,
            "players": [
                {
                    "player_id": i,
                    "action_proposed": actions[i],
                    "policy_diagnostics": {
                        key: value for key, value in diagnostics[i].items()
                        if key != "_decision_context_record"
                    },
                }
                for i in range(8)
            ],
        })
        elapsed = (
            time.monotonic() - self._preparation_started_at
            if wall_clock_enabled and self._preparation_started_at is not None
            else 0.0
        )
        fallback_actions: dict[int, list[int]] = {}
        fallback_diagnostics: dict[int, dict] = {}
        if (
            wall_clock_enabled
            and elapsed >= self.config.backline_fallback_seconds
            and not self._backline_fallback_checked
        ):
            # Run the safety check once at second 5, before the 6-second deadline.
            # If inference crosses the deadline, the fallback is still applied in
            # this batch before the native engine resolves combat.
            self._backline_fallback_checked = True
            for player_id in range(8):
                player = next(
                    (p for p in self.public_state.get("players", [])
                     if int(p.get("player_id", -1)) == player_id),
                    {},
                )
                if not player.get("alive", True):
                    continue
                round_action_counts = getattr(self, "_round_action_counts", None)
                if round_action_counts is not None and round_action_counts[player_id] >= 10:
                    continue
                fallback = self._backline_fallback_action(player_id)
                if fallback is None:
                    continue
                fallback_actions[player_id] = fallback
                actions[player_id] = fallback
                previous_diagnostic = diagnostics[player_id]
                fallback_diagnostics[player_id] = previous_diagnostic
                diagnostics[player_id] = {
                    "action_name": "MOVE_BENCH",
                    "action": fallback,
                    "status": "viewer_backline_fallback_at_5s",
                    "decision_sequence": previous_diagnostic.get("decision_sequence"),
                    "player_decision_sequence": previous_diagnostic.get("player_decision_sequence"),
                    "engine_match_id": previous_diagnostic.get("engine_match_id"),
                    "round": previous_diagnostic.get("round"),
                    "_decision_context_record": previous_diagnostic.get("_decision_context_record"),
                    "composition_id": previous_diagnostic.get("composition_id"),
                    "composition_version": previous_diagnostic.get("composition_version"),
                }
                self._emit("backline_fallback", {
                    "player_id": player_id,
                    "action": fallback,
                    "reason": "under level capacity with a bench unit and free backline slot",
                })

        timer_expired = (
            wall_clock_enabled and elapsed >= self.config.preparation_seconds
        )
        if timer_expired:
            # The 6-second deadline ends viewer preparation. Preserve the
            # inference identity even when its proposed action is replaced by PASS.
            previous_diagnostics = diagnostics
            actions = [[6, 0, 0, 0, 0, 0] for _ in range(8)]
            diagnostics = [
                {
                    "action_name": "PASS",
                    "action": action,
                    "status": "preparation_timeout",
                    "decision_sequence": previous_diagnostics[player_id].get("decision_sequence"),
                    "round": previous_diagnostics[player_id].get("round"),
                    "_decision_context_record": previous_diagnostics[player_id].get("_decision_context_record"),
                    "player_decision_sequence": previous_diagnostics[player_id].get("player_decision_sequence"),
                    "engine_match_id": previous_diagnostics[player_id].get("engine_match_id"),
                    "composition_id": previous_diagnostics[player_id].get("composition_id"),
                    "composition_version": previous_diagnostics[player_id].get("composition_version"),
                }
                for player_id, action in enumerate(actions)
            ]
            for player_id, fallback in fallback_actions.items():
                actions[player_id] = fallback
                previous_diagnostic = fallback_diagnostics.get(player_id, {})
                diagnostics[player_id] = {
                    "action_name": "MOVE_BENCH",
                    "action": fallback,
                    "status": "viewer_backline_fallback_at_5s",
                    "decision_sequence": previous_diagnostic.get("decision_sequence"),
                    "player_decision_sequence": previous_diagnostic.get("player_decision_sequence"),
                    "engine_match_id": previous_diagnostic.get("engine_match_id"),
                    "round": previous_diagnostic.get("round"),
                    "_decision_context_record": previous_diagnostic.get("_decision_context_record"),
                    "composition_id": previous_diagnostic.get("composition_id"),
                    "composition_version": previous_diagnostic.get("composition_version"),
                }

        # One native step is a simultaneous eight-seat lobby step. Only the
        # viewer enables wall-clock waiting; training remains action-count based.
        try:
            obs, rewards, done, info = self.lobby.step(
                actions, timer_enabled=wall_clock_enabled, timer_expired=timer_expired
            )
        except Exception as exc:
            # Cleanup failures must never replace the original native step error.
            try:
                self._record_termination("failed", "step_error", exc)
            except Exception:
                pass
            try:
                self._persist_composition_diagnostics()
            except Exception:
                pass
            try:
                self._flush_close_log()
            except Exception:
                pass
            raise
        # Combat snapshots are emitted by this native step for the exact
        # decision that supplied its actions. Correlate them before persisting
        # policy context; never attach last round's combat evidence to the next
        # observation merely because match/player IDs happen to agree.
        combat_snapshots = info.get("combat_snapshots", []) if isinstance(info, Mapping) else []
        for player_id, diagnostic in enumerate(diagnostics):
            if not isinstance(diagnostic, dict):
                continue
            action = diagnostic.get("action")
            target_slot = None
            if isinstance(action, (list, tuple)) and len(action) >= 6:
                if int(action[0]) == 3:
                    target_slot = int(action[3])
                elif int(action[0]) == 4:
                    target_slot = int(action[5])
            if target_slot is not None:
                matching_combat, match_reason = find_combat_snapshot_for_decision(
                    combat_snapshots,
                    match_id=diagnostic.get("engine_match_id"),
                    player_id=player_id,
                    round_number=diagnostic.get("round"),
                    decision_sequence=diagnostic.get("decision_sequence"),
                    player_decision_sequence=diagnostic.get("player_decision_sequence"),
                )
                diagnostic["combat_start_threat_assessment"] = (
                    assess_combat_start_threat(target_slot, matching_combat)
                    if matching_combat is not None else {
                        "status": "inconclusive",
                        "reason": match_reason,
                        "phase": None,
                        "slot": target_slot,
                        "threatened": None,
                        "evidence_source": "unavailable",
                    }
                )
            context_record = diagnostic.pop("_decision_context_record", None)
            if isinstance(context_record, dict):
                # Keep the action log and its SQLite decision context on the exact
                # same native identity. This is a field copy, never a temporal join.
                _backfill_decision_identity_from_context(diagnostic, context_record)
            if isinstance(context_record, dict) and self._decision_context_writer is not None:
                execution_override = diagnostic.get("status")
                if execution_override in {
                    "viewer_backline_fallback_at_5s",
                    "preparation_timeout",
                }:
                    override_evidence = {
                        "status": execution_override,
                        "action_name": diagnostic.get("action_name"),
                        "action": _jsonable(diagnostic.get("action")),
                        "decision_sequence": diagnostic.get("decision_sequence"),
                        "player_decision_sequence": diagnostic.get("player_decision_sequence"),
                    }
                    if diagnostic.get("combat_start_threat_assessment") is not None:
                        override_evidence["combat_start_threat_assessment"] = _jsonable(
                            diagnostic["combat_start_threat_assessment"]
                        )
                    context_record["viewer_execution_override"] = override_evidence
                else:
                    context_record["policy_output"] = _jsonable(diagnostic)
                self._decision_context_writer.append(context_record)
        if self._decision_context_writer is not None:
            self._decision_context_writer.flush()

        self.obs = obs
        self.last_actions = actions
        self.last_policy = diagnostics
        self.last_rewards = np.asarray(rewards, dtype=np.float32)
        self.last_info = info

        # Deterministic argmax can otherwise chain novel but useless moves.
        # Use the engine's realized action reward as feedback: after two
        # consecutive non-positive movement rewards, prefer PASS for this round.
        action_rewards = info.get("action_rewards")
        if action_rewards is not None:
            try:
                reward_values = np.asarray(action_rewards, dtype=np.float32).reshape(-1)
                for player_id, action in enumerate(actions):
                    if player_id >= len(reward_values):
                        break
                    if int(action[0]) in (3, 4):
                        if float(reward_values[player_id]) <= 0.0:
                            self._non_improving_movement_streak[player_id] += 1
                        else:
                            self._non_improving_movement_streak[player_id] = 0
                    elif int(action[0]) != 6:
                        self._non_improving_movement_streak[player_id] = 0
            except (TypeError, ValueError):
                pass

        self.masks = self.lobby.get_action_masks()
        self.public_state = self.lobby.get_public_state()
        self._refresh_audit_snapshot()
        self.step_count += 1
        self.finished = bool(done or self.public_state.get("finished", False))
        if self.finished:
            self._record_termination("completed", "engine_finished")
            self._persist_composition_diagnostics()
            # Combat advances the round; the next call starts a fresh 5-second window.
        if any(str(event).strip() == "ROUND_RESOLVED" for event in info.get("events", [])):
            self._preparation_started_at = None
            self._preparation_round = None
            self._passed_players.clear()
            self._round_action_counts = [0] * 8
            self._non_improving_movement_streak = [0] * 8
            self._backline_fallback_checked = False
        after = self._snapshot_for_event()
        self._emit("step_completed", {
            "actions_submitted": actions,
            "rewards": self.last_rewards,
            "action_rewards": info.get("action_rewards"),
            "combat_rewards": info.get("combat_rewards"),
            "placement_rewards": info.get("placement_rewards"),
            "engine_events": info.get("events", []),
            "before": before,
            "after": after,
            "players": after.get("players", []),
        })
        if self._session_event_writer is not None:
            self._session_event_writer.flush()
        if self._player_log_writer is not None:
            self._player_log_writer.record_step(
                before=before,
                after=after,
                actions=actions,
                diagnostics=diagnostics,
                rewards=self.last_rewards,
                info={**info, "audit_snapshot": self.audit_snapshot},
                action_masks_before=action_masks_before,
                action_masks_after=self.masks,
                step=self.step_count,
                finished=self.finished,
            )
        if self.finished:
            self._emit("match_finished", {
                "ranking": self.public_state.get("ranking", []),
                "winner_id": self.public_state.get("winner_id"),
                "final_snapshot": after,
            })
            self._persist_composition_diagnostics()
            self._flush_close_log()
        elif self._session_event_writer is not None:
            self._session_event_writer.flush()
        return after

    def _flush_close_log(self):
        if self._player_log_writer is not None:
            self._player_log_writer.close()
            self._player_log_writer = None
        if self._decision_context_writer is not None:
            self._decision_context_writer.close()
            self._decision_context_writer = None
        if self._session_event_writer is not None:
            self._session_event_writer.close()
            self._session_event_writer = None
        self._persist_composition_diagnostics()
        self._persist_strategic_pivot_diagnostics()
        if self._sqlite_store is not None:
            self._sqlite_store.set_metadata({
                "last_step": int(self.step_count),
                "last_round": self.public_state.get("round"),
                "last_stage": self.public_state.get("stage"),
                "finished": bool(self.finished),
                "record_counts": self._sqlite_store.counts(),
                "integrity_check": self._sqlite_store.integrity_check(),
                "closed_at": datetime.now(timezone.utc).isoformat(),
            })
            self._sqlite_store.close()
            self._sqlite_store = None

    def load_replay(self, path: str | Path):
        source = Path(path).expanduser().resolve()
        if source.is_dir():
            legacy_stream = source / "events.jsonl"
            structured_player_log = source / "player_1_log.json"
            legacy_text_log = source / "player_1_log.tft"
            if legacy_stream.is_file():
                source = legacy_stream
            elif structured_player_log.is_file():
                source = structured_player_log
            else:
                source = legacy_text_log
        if not source.is_file():
            raise FileNotFoundError(source)

        events = []
        if source.suffix.casefold() in {".tft", ".txt"}:
            # Historical .tft logs are human-readable timelines, not structured
            # Engine replays. Preserve their exact text and ordering without
            # fabricating actions, board states, rewards or Engine identities.
            lines = read_partitioned_text(source).splitlines()
            events = [
                {
                    "schema_version": 1,
                    "sequence_id": line_number,
                    "event_type": "legacy_text_line",
                    "legacy_source_format": "tft_text_v1",
                    "legacy_line_number": line_number,
                    "text": line,
                }
                for line_number, line in enumerate(lines, 1)
                if line.strip()
            ]
        elif source.suffix.casefold() == ".json":
            try:
                document = read_partitioned_json_document(source)
            except (OSError, ValueError) as exc:
                raise ValueError(f"Log JSON inválido: {exc}") from exc
            if not isinstance(document, dict) or document.get("schema_version") not in (1, 2):
                raise ValueError("Versão ou estrutura do log JSON não suportada.")
            if document.get("log_format") == "tft_player_log":
                events = document.get("entries", [])
            elif isinstance(document.get("events"), list):
                events = document["events"]
            else:
                raise ValueError("O JSON não contém entries de um log de jogador.")
        else:
            # Compatibility reader only: new sessions no longer write JSONL.
            with source.open("r", encoding="utf-8") as stream:
                for line_no, line in enumerate(stream, 1):
                    if not line.strip():
                        continue
                    try:
                        event = json.loads(line)
                    except json.JSONDecodeError as exc:
                        raise ValueError(f"Replay JSONL legado inválido na linha {line_no}: {exc}") from exc
                    events.append(event)

        if not isinstance(events, list):
            raise ValueError("O arquivo de replay precisa conter uma lista de eventos.")
        for index, event in enumerate(events, 1):
            if not isinstance(event, dict) or event.get("schema_version") != 1:
                raise ValueError(f"Evento {index} possui esquema ausente ou incompatível.")
        seq = [int(e.get("sequence_id", -1)) for e in events]
        if seq != sorted(seq) or len(seq) != len(set(seq)):
            raise ValueError("Replay com sequence_id duplicado ou fora de ordem.")

        if self.started and not self.finished and self._session_dir is not None:
            self._record_termination("interrupted", "replay_loaded")
        self._persist_composition_diagnostics()
        self._flush_close_log()
        if self.lobby is not None:
            self.lobby.close()
            self.lobby = None
        self.policy = None
        self.obs = None
        self.masks = None
        self.started = False
        self.finished = False
        self._metadata_path = None
        self._session_dir = None
        self.live_events = []
        self.replay_events = events
        self.replay_cursor = 0
        self.replay_mode = True
        return len(events)

    def replay_event(self, index: int):
        if not self.replay_mode:
            raise RuntimeError("Nenhum replay carregado.")
        if not self.replay_events:
            return None
        self.replay_cursor = max(0, min(int(index), len(self.replay_events) - 1))
        return self.replay_events[self.replay_cursor]

    def close(self, reason: str = "manual_close", *, preserve_session_reference: bool = False):
        session_dir = self._session_dir
        termination_status = self._termination_status
        termination_recorded = self._termination_recorded
        if self.started and not self.finished and session_dir is not None:
            self._record_termination("interrupted", reason)
            termination_status = self._termination_status
            termination_recorded = self._termination_recorded
        self._persist_composition_diagnostics()
        self._flush_close_log()
        if self.lobby is not None:
            self.lobby.close()
            self.lobby = None
        self.policy = None
        self.obs = None
        self.masks = None
        self.started = False
        self.finished = False
        self._metadata_path = None
        self._session_dir = session_dir if preserve_session_reference else None
        self._termination_recorded = termination_recorded if preserve_session_reference else False
        self._termination_status = termination_status if preserve_session_reference else "not_started"
        self._composition_diagnostics_written = 0
        self._composition_diagnostics_episode_id = None
        self._strategic_pivot_diagnostics_written = 0
        self.recurrent_identity_by_player = [None] * 8
        self._reset_strategy_tracking()
        self._sequence = 0
        self.replay_events = []
        self.live_events = []
        self.replay_mode = False
        self.replay_cursor = 0
