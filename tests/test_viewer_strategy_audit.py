from copy import deepcopy
import os
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch

import numpy as np
import torch

# ViewerSession only needs the wrapper type at import time; the test injects a fake lobby.
_cpp_lobby_stub = ModuleType("cpp_lobby_env")
_cpp_lobby_stub.CppTFTLobbyWrapper = object
sys.modules.setdefault("cpp_lobby_env", _cpp_lobby_stub)

from policy import ACTION_DIMS, TFTPolicy
from strategic_decision_boundary import STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD
from semantic_observation import (
    SEMANTIC_STATE_CONTRACT_ID, SEMANTIC_NUMERIC_DIM,
    SEMANTIC_ENTITY_SLOTS, SEMANTIC_ENTITY_FEATURES, SEMANTIC_GLOBAL_FEATURES,
)
from viewer.session import (
    ViewerConfig, ViewerSession, _composition_plan_audit_context,
)
from semantic_fixtures import semantic_policy_state


class _NativeLobby:
    def __init__(self):
        self.snapshot = {
            "engine_instance_id": "engine-a",
            "episode_id": 77,
            "decision_sequence": 101,
            "stage": 1,
            "round": 1,
            "native_state_snapshot": {
                "contract_id": "tft.native-state-snapshot",
                "contract_version": 8,
                "producer": "TFTEngine::get_audit_snapshot",
                "source_namespace": "tft.engine.observation-snapshot",
                "players": [{"player_id": index, "strategic_state": {}} for index in range(8)],
                "player_decision_sequences": [1] * 8,
            },
        }

    def get_snapshot_metadata(self):
        return self.snapshot


def _policy_mask():
    shapes = {
        "type_mask": (9,), "shop_mask": (5,), "bench_source_mask": (9,),
        "board_target_mask": (28,), "board_source_mask": (28,),
        "board_move_target_masks": (28, 28), "bench_move_source_mask": (9,),
        "bench_to_board_target_masks": (9, 28), "item_inventory_mask": (9,),
        "item_component_first_mask": (10,), "item_component_pair_masks": (10, 10),
        "item_target_mask": (37,),
    }
    result = {key: np.zeros(shape, dtype=np.bool_) for key, shape in shapes.items()}
    result["type_mask"][6] = True
    return result


def _viewer_session(policy, recommendation):
    session = ViewerSession()
    session.policy = deepcopy(policy)
    session.policy.eval()
    session.recurrent_states = torch.zeros((8, session.policy.recurrent_hidden_size))
    session.recurrent_identity_by_player = [None] * 8
    session._reset_strategy_tracking()
    session.obs = np.zeros((8, 1), dtype=np.float32)
    session.masks = [_policy_mask() for _ in range(8)]
    session.lobby = _NativeLobby()
    session.config = ViewerConfig(Path("checkpoint.pt"), seed=17, deterministic=True)
    session.semantic_state_contract = {
        "contract": {"contract_id": SEMANTIC_STATE_CONTRACT_ID},
        "sha256": "a" * 64,
    }
    session.champion_id_map = {}
    session.step_count = 1
    session.last_rewards = np.zeros(8, dtype=np.float32)
    session.audit_snapshot = {
        "players": [{
            "player_id": 0,
            "shadow_composition": {
                "engine_match_id": 77,
                "player_id": 0,
                "round": 1,
                "sequence": 1,
                "player_sequence": 1,
                "player_decision_sequence": 1,
                "composition_id": "comp-a",
                "composition_version": 1,
                "action_evaluator_comparison": {
                    "baseline": {"stale": False, "recommended_action": 1},
                    "contextual": {
                        "stale": False,
                        "identity": {
                            "match_id": 77, "player_id": 0, "round": 1,
                            "sequence": 1, "composition_id": "comp-a",
                            "composition_version": 1,
                        },
                        "recommended_action": recommendation,
                        "candidates": [],
                    },
                    "comparison": {"comparison_available": True, "diverged": True},
                    "native_action_resolution": {"accepted": False},
                },
            },
        }]
    }
    return session




def test_viewer_keeps_active_strategy_until_next_evidence_boundary():
    torch.manual_seed(456)
    with patch.dict(os.environ, {"TFT_GRU_COMPILE": "0"}):
        policy = TFTPolicy(
            obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16, semantic_vocab_size=8
        )
    with torch.no_grad():
        policy.strategy_head.weight.zero_()
        policy.strategy_head.bias.zero_()
        policy.strategy_head.bias[1] = 1.0
    session = _viewer_session(policy, recommendation=4)
    fixture = semantic_policy_state(1)
    semantic = {
        "numeric": fixture["numeric"][0].tolist(),
        "champion_ids": fixture["champion_ids"][0].tolist(),
        "sha256": "c" * 64,
        "identity": {"strategic_owner_provenance": {}},
    }
    with patch("viewer.session.project_native_player_state", return_value=semantic):
        _, initial = session._action_for_player(0)
        _, continued = session._action_for_player(0)
    assert initial["strategy_decision"]["boundary"] is True
    assert initial["strategy_decision"]["active_strategy"] == "ACCUMULATE_RESOURCES"
    assert continued["strategy_decision"]["boundary"] is False
    assert continued["strategy_decision"]["sampled_strategy"] is None
    assert continued["strategy_decision"]["active_strategy"] == "ACCUMULATE_RESOURCES"
    assert continued["strategy_decision"]["transition"] is False

def test_evaluator_recommendation_does_not_change_viewer_fallback_action():
    with patch.dict(os.environ, {"TFT_GRU_COMPILE": "0"}):
        policy = TFTPolicy(
            obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16, semantic_vocab_size=8
        )
    first = _viewer_session(policy, recommendation=1)
    second = _viewer_session(policy, recommendation=4)
    for session in (first, second):
        session.audit_snapshot["players"][0].update({
            "level": 1,
            "board": [{"occupied": False} for _ in range(28)],
            "bench": [{"occupied": True, "champion_id": 10}],
        })
        session.masks[0]["type_mask"][3] = True
        session.masks[0]["bench_to_board_target_masks"][0][21] = True
    assert first._backline_fallback_action(0) == second._backline_fallback_action(0)


def test_viewer_audit_instrumentation_is_not_imported_by_training_hot_path():
    trainer_source = (
        Path(__file__).resolve().parents[1] / "trainer.py"
    ).read_text(encoding="utf-8")
    assert "viewer.session" not in trainer_source
    assert "viewer.decision_trace_audit" not in trainer_source
    assert "composition_plan_audit_context" not in trainer_source


def test_native_composition_and_target_level_are_reported_with_exact_policy_delivery():
    numeric = [0.0] * SEMANTIC_NUMERIC_DIM
    numeric[17] = 1.0
    numeric[70] = 1.0
    numeric[71] = 0.8
    numeric[SEMANTIC_GLOBAL_FEATURES + 6] = 1.0
    numeric[SEMANTIC_GLOBAL_FEATURES + 7] = 1.0
    strategic = {
        "active_composition_valid": True,
        "active_composition_id": "comp-a",
        "active_composition_version": 2,
        "direction_valid": True,
        "direction_identity": "Bruiser",
        "composition_target_level_valid": True,
        "composition_target_level_evidence_current": True,
        "composition_target_level_composition_id": "comp-a",
        "composition_target_level_composition_version": 2,
        "composition_target_level": 8,
        "composition_target_level_previous": 7,
        "composition_target_level_plan_version": 3,
        "composition_target_level_selected_round": 3,
        "composition_target_level_reason": "target_level_raised_after_material_evidence_improvement",
        "composition_target_level_provenance": "native.composition-target-level.v1",
        "composition_target_level_revision_reason": "target_level_raised_after_material_evidence_improvement",
        "composition_target_level_evidence": {"available_mask": 7, "round": 3},
    }
    semantic = {
        "numeric": numeric,
        "contract_id": SEMANTIC_STATE_CONTRACT_ID,
        "identity": {
            "strategic_owner_provenance": {
                "contract_id": "tft.strategic-owner-observation",
                "strategic_context_sequence": 3,
            }
        },
    }
    result = _composition_plan_audit_context({"strategic_state": strategic}, semantic)
    assert result["composition"]["status"] == "available"
    assert result["composition"]["identity"] == "comp-a"
    assert result["target_level"]["status"] == "available"
    assert result["target_level"]["selected"] == 8
    assert result["policy_delivery"]["composition_validity_in_semantic_encoder"] is True
    assert result["policy_delivery"]["composition_membership_in_semantic_encoder"] is True
    assert result["policy_delivery"]["target_level_in_semantic_encoder"] is True
    assert result["policy_delivery"]["composition_identity_in_policy_input"] is False

    strategic["composition_target_level_evidence_current"] = False
    numeric[70] = 0.0
    numeric[71] = 0.0
    stale = _composition_plan_audit_context({"strategic_state": strategic}, semantic)
    assert stale["target_level"]["status"] == "stale"
    assert stale["target_level"]["selected"] is None
    assert stale["policy_delivery"]["target_level_in_semantic_encoder"] is False

def test_viewer_strategy_and_action_are_independent_of_evaluator_recommendation():
    torch.manual_seed(1234)
    with patch.dict(os.environ, {"TFT_GRU_COMPILE": "0"}):
        policy = TFTPolicy(
            obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16, semantic_vocab_size=8
        )
    with torch.no_grad():
        policy.strategy_head.weight.zero_()
        policy.strategy_head.bias.zero_()
        policy.strategy_head.bias[1] = 1.0

    fixture = semantic_policy_state(1)
    semantic = {
        "numeric": fixture["numeric"][0].tolist(),
        "champion_ids": fixture["champion_ids"][0].tolist(),
        "sha256": "b" * 64,
        "identity": {"strategic_owner_provenance": {}},
    }
    first = _viewer_session(policy, recommendation=1)
    second = _viewer_session(policy, recommendation=4)

    with patch("viewer.session.project_native_player_state", return_value=semantic):
        torch.manual_seed(987)
        first_action, first_diag = first._action_for_player(0)
        torch.manual_seed(987)
        second_action, second_diag = second._action_for_player(0)

    assert first_action == second_action
    assert first_diag["strategy_decision"] == second_diag["strategy_decision"]
    assert first_diag["strategy_decision"]["active_strategy"] == "ACCUMULATE_RESOURCES"
    assert first_diag["strategy_decision"]["action_policy_conditioning"] is True
    assert first_diag["composition_plan_context"]["composition"]["status"] == "unavailable"
    assert first_diag["composition_plan_context"]["target_level"]["status"] == "unavailable"
    assert SEMANTIC_NUMERIC_DIM == len(semantic["numeric"])



def test_viewer_reopens_ppo_strategy_when_gold_crosses_50():
    torch.manual_seed(456)
    with patch.dict(os.environ, {"TFT_GRU_COMPILE": "0"}):
        policy = TFTPolicy(
            obs_dim=1, action_dims=ACTION_DIMS, hidden_size=16, semantic_vocab_size=8
        )
    session = _viewer_session(policy, recommendation=4)
    fixture = semantic_policy_state(1)
    semantic = {
        "numeric": fixture["numeric"][0].tolist(),
        "champion_ids": fixture["champion_ids"][0].tolist(),
        "sha256": "d" * 64,
        "identity": {"strategic_owner_provenance": {}},
    }
    semantic["numeric"][5] = 49.0 / 200.0

    with patch("viewer.session.project_native_player_state", return_value=semantic):
        _, initial = session._action_for_player(0)
        semantic["numeric"][5] = 50.0 / 200.0
        _, investment_review = session._action_for_player(0)

    assert initial["strategy_decision"]["boundary"] is True
    assert investment_review["strategy_decision"]["boundary"] is True
    assert investment_review["strategy_decision"]["boundary_reason_code"] == (
        STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD
    )
    assert investment_review["strategy_decision"]["boundary_reason"] == "gold_investment_review"
