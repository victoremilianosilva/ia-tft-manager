"""Regression tests for deterministic checkpoint evaluation helpers.

These tests avoid training and real checkpoint files. They validate action/mask
plumbing and ensure evaluation refuses incomplete match results instead of
silently manufacturing placements.
"""
from __future__ import annotations

import copy
import hashlib
import json
import numpy as np
import pytest
import torch

from scripts.audit_strategic_policy import _action_dict as strategic_action_dict, _json_masks, _player_gold

from semantic_observation import SEMANTIC_NUMERIC_DIM, SEMANTIC_ENTITY_SLOTS

from scripts.evaluate_checkpoints import (
    ACTION_DIMS,
    action_dict,
    as_mask_batch,
    policy_actions,
    run_match,
    summarize_paired_seeds,
    candidate_slots_for_seed,
    validate_candidate_slots,
    run_paired_evaluation,
    write_paired_evaluation_artifacts,
)


def test_action_dict_preserves_all_six_action_components():
    assert action_dict([3, 4, 8, 27, 6, 19]) == {
        "type": 3,
        "shop_slot": 4,
        "bench_slot": 8,
        "board_target": 27,
        "board_source": 6,
        "conditioned_board_target": 19,
    }

def test_checkpoint_evaluator_uses_current_item_policy_dimensions():
    assert ACTION_DIMS == [9, 5, 9, 28, 28, 28]


def test_action_dict_serializes_inventory_equip_arguments_for_native_adapter():
    result = action_dict([7, 3, 11, 0, 0, 0])
    assert result["type"] == 7
    assert result["item_slot"] == 3
    assert result["item_target"] == 11


def test_action_dict_serializes_craft_and_equip_arguments_for_native_adapter():
    result = action_dict([8, 2, 4, 15, 0, 0])
    assert result["type"] == 8
    assert result["component_first"] == 2
    assert result["component_second"] == 4
    assert result["item_target"] == 15


def test_as_mask_batch_selects_requested_players_and_keeps_boolean_dtype():
    masks = [
        {"type_mask": np.array([True, False]), "shop_mask": np.array([False, True, True])},
        {"type_mask": np.array([False, True]), "shop_mask": np.array([True, False, True])},
        {"type_mask": np.array([True, True]), "shop_mask": np.array([True, True, False])},
    ]

    batch = as_mask_batch(masks, [2, 0], torch.device("cpu"))

    assert batch["type_mask"].dtype == torch.bool
    assert batch["shop_mask"].dtype == torch.bool
    torch.testing.assert_close(
        batch["type_mask"],
        torch.tensor([[True, True], [True, False]]),
    )
    torch.testing.assert_close(
        batch["shop_mask"],
        torch.tensor([[True, True, False], [False, True, True]]),
    )


class _FakePolicy:
    def get_action(self, observations, masks, deterministic, semantic_state):
        assert deterministic is True
        assert observations.ndim == 2
        assert all(mask.dtype == torch.bool for mask in masks.values())
        assert semantic_state["numeric"].shape == (observations.shape[0], SEMANTIC_NUMERIC_DIM)
        assert semantic_state["champion_ids"].shape == (observations.shape[0], SEMANTIC_ENTITY_SLOTS)
        actions = torch.zeros((observations.shape[0], 6), dtype=torch.int64)
        actions[:, 0] = 6  # PASS
        return actions, None, None


def test_policy_actions_carries_memory_and_resets_on_native_episode_change():
    class _RecurrentFakePolicy:
        recurrent_hidden_size = 4

        def __init__(self):
            self.starts = []
            self.states = []

        def get_action(
            self, observations, masks, deterministic, semantic_state,
            recurrent_state, episode_start, return_recurrent_state,
        ):
            assert deterministic is True
            assert return_recurrent_state is True
            self.starts.append(episode_start.clone())
            self.states.append(recurrent_state.clone())
            next_state = recurrent_state + 1.0
            actions = torch.zeros((observations.shape[0], 6), dtype=torch.int64)
            actions[:, 0] = 6
            return actions, None, None, None, next_state

    observations = np.zeros((4, 12), dtype=np.float32)
    masks = [{"type_mask": np.ones(9, dtype=np.bool_)} for _ in range(4)]
    semantic_state = {
        "numeric": torch.zeros((2, SEMANTIC_NUMERIC_DIM), dtype=torch.float32),
        "champion_ids": torch.zeros((2, SEMANTIC_ENTITY_SLOTS), dtype=torch.long),
        "identities": [
            {"engine_instance_id": "engine-a", "episode_id": "episode-1", "player_id": 1},
            {"engine_instance_id": "engine-a", "episode_id": "episode-1", "player_id": 3},
        ],
        "hashes": ["a" * 64, "b" * 64],
        "contract_id": "tft.ppo.semantic-native-state.v9",
        "contract_hash": "c" * 64,
    }
    policy = _RecurrentFakePolicy()
    memory = {
        "states": torch.zeros((8, 4), dtype=torch.float32),
        "identities": [None] * 8,
    }
    policy_actions(
        policy, observations, masks, [1, 3], torch.device("cpu"), semantic_state,
        recurrent_memory=memory,
    )
    assert policy.starts[0].tolist() == [True, True]
    assert memory["states"][1].tolist() == [1.0] * 4
    assert memory["states"][3].tolist() == [1.0] * 4

    semantic_state["identities"][0]["episode_id"] = "episode-2"
    policy_actions(
        policy, observations, masks, [1, 3], torch.device("cpu"), semantic_state,
        recurrent_memory=memory,
    )
    assert policy.starts[1].tolist() == [True, False]
    assert policy.states[1][0].tolist() == [0.0] * 4
    assert policy.states[1][1].tolist() == [1.0] * 4


def test_policy_actions_returns_one_six_component_action_per_requested_index():
    observations = np.zeros((4, 12), dtype=np.float32)
    masks = [{"type_mask": np.ones(9, dtype=np.bool_)} for _ in range(4)]

    semantic_state = {
        "numeric": torch.zeros((2, SEMANTIC_NUMERIC_DIM), dtype=torch.float32),
        "champion_ids": torch.zeros((2, SEMANTIC_ENTITY_SLOTS), dtype=torch.long),
        "identities": [{"player_id": 1}, {"player_id": 3}],
        "hashes": ["a" * 64, "b" * 64],
        "contract_id": "tft.ppo.semantic-native-state.v8",
        "contract_hash": "c" * 64,
    }
    result = policy_actions(
        _FakePolicy(),
        observations,
        masks,
        [1, 3],
        torch.device("cpu"),
        semantic_state,
    )

    assert result == {1: [6, 0, 0, 0, 0, 0], 3: [6, 0, 0, 0, 0, 0]}


class _FakePlayer:
    def __init__(self, alive=True):
        self.alive = alive


def _empty_unit():
    return {"occupied": False, "champion_id": "", "star": 0, "cost": 0,
            "items": [], "trait_names": []}


def _native_player(player_id, sequence=1):
    return {
        "player_id": player_id, "hp": 100, "damage_taken": 0, "alive": True,
        "wins": 0, "losses": 0, "placement": None,
        "opponent_id": (player_id + 1) % 8, "gold": 10, "level": 1, "xp": 0,
        "win_streak": 0, "loss_streak": 0, "gold_before_interest": 10,
        "interest_if_resolved_now": 1, "actions_taken_this_round": 0,
        "board_move_age": [0] * 28,
        "board_quality_score": 0.0,
        "board_positional_score": 0.0,
        "board_structural_score": 0.0,
        "board_exposed_carries": 0,
        "board_frontline_count": 0,
        "board_isolated_frontline_count": 0,
        "board_important_bench_units_unplayed": 0,
        "board_frontline_lane_count": 0,
        "board_exposed_main_carries": 0,
        "board_fragile_frontline_count": 0,
        "board_missing_frontline_count": 0,
        "board_missing_backline_count": 0,
        "board_active_trait_count": 0,
        "board_strategic_fit_score": 0.0,
        "board_unit_quality_score": 0.0,
        "board_trait_coherence_score": 0.0,
        "item_component_features": [0.0] * 10,
        "item_inventory_features": [[0.0] * 17 for _ in range(9)],
        "item_recipe_features": [[0.0] * 17 for _ in range(100)],
        "item_inventory_target_fit": [[0.0] * 37 for _ in range(9)],
        "item_recipe_target_fit": [[0.0] * 37 for _ in range(100)],
        "pending_anvil_option_features": [[0.0] * 11 for _ in range(9)],
        "pending_anvil": False, "pending_anvil_sequence": 0,
        "pending_anvil_kind": -1, "pending_anvil_options": [],
        "item_components": [], "item_inventory": [],
        "item_component_catalog": [f"component_{i}" for i in range(10)],
        "equipped_items": [],
        "board": [_empty_unit() for _ in range(28)],
        "bench": [_empty_unit() for _ in range(9)],
        "shop": [_empty_unit() for _ in range(5)],
        "strategic_state": {
            "contract_id": "tft.strategic-owner-observation", "contract_version": 4,
            "source_namespace": "tft.engine.strategic-owners",
            "producer": "TFTEngine::get_audit_snapshot",
            "episode_id": 1, "player_decision_sequence": sequence,
            "strategic_context_sequence": sequence, "player_id": player_id, "round": 1,
            "active_composition_valid": False, "active_composition_id": "",
            "active_composition_version": 0,
            "composition_target_level_valid": False,
            "composition_target_level_evidence_current": False,
            "composition_target_level_composition_id": "",
            "composition_target_level": 0, "composition_target_level_previous": 0,
            "composition_target_level_revision_reason": "",
            "composition_target_level_plan_version": 0,
            "composition_target_level_composition_version": 0,
            "composition_target_level_selected_round": 0,
            "composition_target_level_reason": "target_level_not_selected",
            "composition_target_level_provenance": "native.composition-target-level.v1",
            "composition_target_level_evidence": {
                "available_mask": 0, "round": 0, "stage": 0,
                "current_level": 0, "gold": 0, "hp": 0.0,
                "board_strength": 0.0, "main_carry_cost": 0,
                "main_carry_available": False, "available_target_units": 0,
                "target_unit_count": 0, "target_unit_cost_total": 0,
            },
            "active_unit_ids": [], "active_core_unit_ids": [],
            "direction_valid": False, "direction_identity": "",
            "direction_reference_unit_ids": [], "pivot_candidate_valid": False,
            "pivot_candidate_identity": "", "pivot_target_composition_identity": "",
            "pivot_source_composition_version": 0,
            "pivot_reference_unit_ids": [], "opportunity_cost_available": False,
            "unit_copy_progress": [], "opportunity_costs": [],
            "planner_outputs_valid": False, "planner_output_sequence": 0,
            "unit_priorities": [], "lineup_selected_unit_ids": [],
            "lineup_entry_unit_ids": [], "lineup_exit_unit_ids": [],
            "lineup_deferred_unit_ids": [],
            "strategic_refresh_failed": False, "strategic_refresh_failure_reason": "",
        },
    }


class _FakeLobby:
    def __init__(self, ranking=None, finish=True):
        self.finished = False
        self.players = [_FakePlayer() for _ in range(8)]
        self._ranking = ranking
        self._finish = finish
        self.last_actions = None
        self.sequence = 1

    def get_snapshot_metadata(self):
        return {
            "engine_instance_id": "fake-engine", "episode_id": 1,
            "decision_sequence": self.sequence, "stage": 1, "round": 1,
            "player_decision_sequences": [self.sequence] * 8,
            "native_state_snapshot": {
                "contract_id": "tft.native-state-snapshot", "contract_version": 8,
                "producer": "TFTEngine::get_audit_snapshot",
                "source_namespace": "tft.engine.observation-snapshot",
                "players": [_native_player(i, self.sequence) for i in range(8)],
            },
        }

    def reset(self):
        return np.zeros((8, 12), dtype=np.float32)

    def get_action_masks(self):
        return [{"type_mask": np.ones(7, dtype=np.bool_)} for _ in range(8)]

    def step(self, actions):
        self.last_actions = actions
        self.sequence += 1
        self.finished = self._finish
        ranking = self._ranking or []
        players = [
            {"player_id": player_id, "placement": placement}
            for placement, player_id in enumerate(ranking, start=1)
        ]
        return (
            np.zeros((8, 12), dtype=np.float32),
            np.zeros(8, dtype=np.float32),
            self.finished,
            {"players": players},
        )

    def get_public_state(self):
        return {
            "finished": self.finished,
            "ranking": self._ranking or [],
            "players": [],
        }


def test_run_match_reports_all_eight_players_without_inventing_results():
    ranking = list(range(8))
    lobby = _FakeLobby(ranking=ranking)
    rows = run_match(
        factory=lambda seed: lobby,
        baseline=_FakePolicy(),
        candidate=_FakePolicy(),
        candidate_slots={0, 1, 2, 3},
        seed=123,
        device=torch.device("cpu"),
        catalog_map={"TFT_TestChampion": 0},
        max_steps=2,
    )

    assert len(rows) == 8
    assert {row["player_id"] for row in rows} == set(range(8))
    assert all(row["placement"] in range(1, 9) for row in rows)
    assert sum(row["win"] for row in rows) == 1
    assert sum(row["placement"] <= 4 for row in rows) == 4


def test_run_match_rejects_incomplete_final_ranking():
    lobby = _FakeLobby(ranking=[0, 1, 2, 3, 4, 5, 6])

    with pytest.raises(RuntimeError, match="não vou inferir rankings ausentes"):
        run_match(
            factory=lambda seed: lobby,
            baseline=_FakePolicy(),
            candidate=_FakePolicy(),
            candidate_slots={0, 1, 2, 3},
            seed=123,
            device=torch.device("cpu"),
            catalog_map={"TFT_TestChampion": 0},
            max_steps=2,
        )


def test_run_match_rejects_match_that_exceeds_step_limit():
    lobby = _FakeLobby(ranking=list(range(8)), finish=False)

    with pytest.raises(RuntimeError, match="excedeu max_steps"):
        run_match(
            factory=lambda seed: lobby,
            baseline=_FakePolicy(),
            candidate=_FakePolicy(),
            candidate_slots={0, 1, 2, 3},
            seed=123,
            device=torch.device("cpu"),
            catalog_map={"TFT_TestChampion": 0},
            max_steps=1,
        )



def test_strategic_audit_captures_gold_from_native_snapshot():
    class FakeLobby:
        def get_audit_snapshot(self):
            return {"players": [{"player_id": 0, "gold": 9}, {"player_id": 1, "gold": 20}]}

        def get_public_state(self):
            raise AssertionError("audit snapshot should already contain gold")

    assert _player_gold(FakeLobby()) == {0: 9, 1: 20}


def test_strategic_audit_records_exact_masks_and_action_components():
    assert strategic_action_dict([5, 4, 8, 27, 6, 19]) == {
        "type": 5,
        "shop_slot": 4,
        "bench_slot": 8,
        "board_target": 27,
        "board_source": 6,
        "conditioned_board_target": 19,
    }
    assert _json_masks({
        "type_mask": np.array([1, 0, 1], dtype=np.float32),
        "shop_mask": np.array([False, True]),
    }) == {"type_mask": [1, 0, 1], "shop_mask": [0, 1]}



def _seed_rows(seed, candidate_placements, baseline_placements):
    rows = []
    for version, placements, player_ids in (
        ("baseline", baseline_placements, range(4, 8)),
        ("candidate", candidate_placements, range(0, 4)),
    ):
        for player_id, placement in zip(player_ids, placements):
            rows.append({
                "seed": seed,
                "player_id": player_id,
                "version": version,
                "placement": placement,
                "win": int(placement == 1),
            })
    return rows


def test_metric_summary_reports_item_usage_and_action_rate():
    from scripts.evaluate_checkpoints import _metric_summary

    summary = _metric_summary([
        {"placement": 1, "win": 1, "actions": 10, "item_actions": 3,
         "equip_actions": 2, "craft_and_equip_actions": 1},
        {"placement": 4, "win": 0, "actions": 10, "item_actions": 1,
         "equip_actions": 1, "craft_and_equip_actions": 0},
    ])
    assert summary["actions"] == 20
    assert summary["item_actions"] == 4
    assert summary["item_action_rate"] == 0.2
    assert summary["equip_actions"] == 3
    assert summary["craft_and_equip_actions"] == 1


def test_paired_seed_summary_reports_deltas_and_bootstrap_interval():
    rows = (
        _seed_rows(100, [1, 2, 3, 4], [5, 6, 7, 8])
        + _seed_rows(101, [1, 2, 3, 4], [4, 5, 6, 7])
    )
    report = summarize_paired_seeds(rows, bootstrap_samples=500, bootstrap_seed=7)

    assert report["seed_count"] == 2
    assert report["baseline"]["mean_placement"] == 6.0
    assert report["candidate"]["mean_placement"] == 2.5
    placement_delta = report["paired_delta_candidate_minus_baseline"]["mean_placement"]
    assert placement_delta["mean"] < 0
    assert placement_delta["bootstrap_95_ci"][1] < 0
    assert len(report["per_seed"]) == 2
    assert report["per_seed"][0]["seed"] == 100


def test_paired_seed_summary_refuses_missing_players_instead_of_inventing_results():
    rows = _seed_rows(100, [1, 2, 3, 4], [5, 6, 7, 8])
    rows.pop()

    with pytest.raises(ValueError, match="exactly four players per policy"):
        summarize_paired_seeds(rows)


def test_paired_seed_summary_rejects_unknown_policy_labels():
    rows = _seed_rows(100, [1, 2, 3, 4], [5, 6, 7, 8])
    rows[0]["version"] = "unknown"

    with pytest.raises(ValueError, match="Unknown policy version"):
        summarize_paired_seeds(rows)


def test_candidate_seat_rotation_is_deterministic_and_balances_all_eight_slots():
    schedules = [candidate_slots_for_seed(seed, master_seed=91) for seed in range(8)]
    assert schedules == [candidate_slots_for_seed(seed, master_seed=91) for seed in range(8)]
    assert all(len(slots) == 4 for slots in schedules)
    appearances = {player_id: 0 for player_id in range(8)}
    for slots in schedules:
        for player_id in slots:
            appearances[player_id] += 1
    assert appearances == {player_id: 4 for player_id in range(8)}


def test_candidate_slot_validation_rejects_duplicates_invalid_ids_and_booleans():
    assert validate_candidate_slots({0, 1, 2, 3}) == {0, 1, 2, 3}
    with pytest.raises(ValueError, match="exactly four"):
        validate_candidate_slots({0, 1, 2})
    with pytest.raises(ValueError, match="exactly four"):
        validate_candidate_slots({0, 1, 2, 2})
    with pytest.raises(ValueError, match="exactly four"):
        validate_candidate_slots({0, 1, 2, 8})
    with pytest.raises(ValueError, match="exactly four"):
        validate_candidate_slots({False, 1, 2, 3})


def test_paired_summary_rejects_duplicate_or_overlapping_player_identity():
    rows = _seed_rows(500, [1, 2, 3, 4], [5, 6, 7, 8])
    rows[-1]["player_id"] = 2
    with pytest.raises(ValueError, match="distinct player IDs"):
        summarize_paired_seeds(rows)


def test_paired_summary_rejects_same_player_assigned_to_both_policies():
    rows = _seed_rows(501, [1, 2, 3, 4], [5, 6, 7, 8])
    rows[-1]["player_id"] = 4
    with pytest.raises(ValueError, match="distinct player IDs|assigns a player"):
        summarize_paired_seeds(rows)


def _evaluation_artifact(checkpoint_sha):
    from semantic_observation import build_semantic_state_checkpoint_contract

    semantic_contract = build_semantic_state_checkpoint_contract({"TFT_TestChampion": 0})
    contract = {
        "contract_id": "tft.ppo-checkpoint-lineage.v1",
        "version": 1,
        "components": {
            "action_mask_contract": {"contract_id": "action-mask-v1"},
            "critic_mask_input_contract": {"contract_id": "critic-mask-v1"},
            "semantic_state_contract": semantic_contract,
            "reward_contract": {"contract_id": "reward-v1"},
        },
        "policy_state_signature": [{"name": "actor.weight", "shape": [4, 3], "dtype": "torch.float32"}],
    }
    canonical = json.dumps(
        contract, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return {
        "checkpoint_sha256": checkpoint_sha,
        "checkpoint_contract": {
            "manifest_version": 1,
            "contract": contract,
            "sha256": hashlib.sha256(canonical).hexdigest(),
        },
    }


def test_paired_evaluation_enforces_lineage_and_emits_rotated_reproducible_results():
    artifact = _evaluation_artifact("a" * 64)
    result = run_paired_evaluation(
        factory=lambda seed: _FakeLobby(ranking=list(range(8))),
        baseline=_FakePolicy(),
        candidate=_FakePolicy(),
        baseline_artifact=artifact,
        candidate_artifact=artifact,
        seeds=[100, 101, 102, 103],
        device=torch.device("cpu"),
        split="validation",
        catalog_map={"TFT_TestChampion": 0},
        master_seed=17,
        max_steps=2,
    )
    assert result["evaluation_mode"] == "evaluation_only"
    assert result["split"] == "validation"
    assert result["summary"]["seed_count"] == 4
    assert len(result["raw_results"]) == 32
    assert len(result["seat_rotation"]) == 4
    assert all(len(item["candidate_player_ids"]) == 4 for item in result["seat_rotation"])


def test_paired_evaluation_rejects_semantically_different_checkpoint_lineages():
    baseline = _evaluation_artifact("a" * 64)
    candidate = _evaluation_artifact("b" * 64)
    candidate["checkpoint_contract"]["contract"]["components"]["reward_contract"] = {
        "contract_id": "reward-v2"
    }
    contract = candidate["checkpoint_contract"]["contract"]
    candidate["checkpoint_contract"]["sha256"] = hashlib.sha256(
        json.dumps(contract, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    with pytest.raises(ValueError, match="not semantically compatible"):
        run_paired_evaluation(
            factory=lambda seed: _FakeLobby(ranking=list(range(8))),
            baseline=_FakePolicy(),
            candidate=_FakePolicy(),
            baseline_artifact=baseline,
            candidate_artifact=candidate,
            seeds=[1],
            device=torch.device("cpu"),
            split="test",
            catalog_map={"TFT_TestChampion": 0},
            max_steps=2,
        )


def test_paired_evaluation_rejects_tampered_lineage_hash_and_duplicate_seeds():
    artifact = _evaluation_artifact("a" * 64)
    tampered = copy.deepcopy(artifact)
    tampered["checkpoint_contract"]["contract"]["version"] = 2
    with pytest.raises(ValueError, match="hash does not match"):
        run_paired_evaluation(
            factory=lambda seed: _FakeLobby(ranking=list(range(8))),
            baseline=_FakePolicy(),
            candidate=_FakePolicy(),
            baseline_artifact=artifact,
            candidate_artifact=tampered,
            seeds=[1],
            device=torch.device("cpu"),
            split="test",
            catalog_map={"TFT_TestChampion": 0},
            max_steps=2,
        )
    with pytest.raises(ValueError, match="non-empty and unique"):
        run_paired_evaluation(
            factory=lambda seed: _FakeLobby(ranking=list(range(8))),
            baseline=_FakePolicy(),
            candidate=_FakePolicy(),
            baseline_artifact=artifact,
            candidate_artifact=artifact,
            seeds=[1, 1],
            device=torch.device("cpu"),
            split="test",
            catalog_map={"TFT_TestChampion": 0},
            max_steps=2,
        )


def test_evaluation_artifacts_are_hash_linked_and_never_overwritten(tmp_path):
    result = {
        "evaluation_mode": "evaluation_only",
        "split": "test",
        "baseline_checkpoint_sha256": "a" * 64,
        "candidate_checkpoint_sha256": "b" * 64,
        "checkpoint_lineage_sha256": "c" * 64,
        "raw_results": [
            {"seed": 9, "player_id": 0, "version": "candidate", "placement": 2,
             "win": 0, "actions": 12, "item_actions": 2,
             "equip_actions": 1, "craft_and_equip_actions": 1}
        ],
        "summary": {"seed_count": 1},
    }
    manifest = {
        "experiment_id": "paired-test-001",
        "code_revision": "d" * 40,
        "engine_build": "native-build-001",
        "catalog_sha256": "e" * 64,
        "split_manifest_sha256": "f" * 64,
        "split": "test",
        "baseline_checkpoint_sha256": "a" * 64,
        "candidate_checkpoint_sha256": "b" * 64,
        "primary_metric": "mean_placement",
        "practical_effect_threshold": 0.15,
    }

    output = tmp_path / "evaluation-001"
    written = write_paired_evaluation_artifacts(result, manifest, output)

    raw = json.loads((output / "raw_results.json").read_text(encoding="utf-8"))
    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))
    report = json.loads((output / "report.json").read_text(encoding="utf-8"))
    assert raw == result["raw_results"]
    assert summary == result["summary"]
    assert report["sha256"]["raw_results_sha256"] == hashlib.sha256(
        json.dumps(raw, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    assert report["sha256"]["experiment_manifest_sha256"] == written["report"]["sha256"]["experiment_manifest_sha256"]
    with pytest.raises(FileExistsError):
        write_paired_evaluation_artifacts(result, manifest, output)


def test_evaluation_artifact_writer_rejects_missing_or_mismatched_manifest(tmp_path):
    result = {
        "evaluation_mode": "evaluation_only", "split": "validation",
        "baseline_checkpoint_sha256": "a" * 64,
        "candidate_checkpoint_sha256": "b" * 64,
        "checkpoint_lineage_sha256": "c" * 64,
        "raw_results": [{"seed": 1}], "summary": {"seed_count": 1},
    }
    with pytest.raises(ValueError, match="experiment manifest is missing"):
        write_paired_evaluation_artifacts(result, {}, tmp_path / "missing")
    manifest = {
        "experiment_id": "mismatch", "code_revision": "d" * 40,
        "engine_build": "build", "catalog_sha256": "e" * 64,
        "split_manifest_sha256": "f" * 64, "split": "test",
        "baseline_checkpoint_sha256": "a" * 64,
        "candidate_checkpoint_sha256": "b" * 64,
        "primary_metric": "mean_placement", "practical_effect_threshold": 0.1,
    }
    with pytest.raises(ValueError, match="split does not match"):
        write_paired_evaluation_artifacts(result, manifest, tmp_path / "mismatch")


def test_paired_evaluator_requires_complete_native_semantic_encoder():
    from action_contract import (
        CRITIC_MASK_FEATURE_DIM,
        CRITIC_MASK_EMBED_DIM,
        build_action_mask_checkpoint_contract,
        build_critic_mask_input_checkpoint_contract,
    )
    from economy_finetuning.paired_evaluator import validate_evaluation_checkpoint_contracts
    from reward_contract import build_reward_checkpoint_contract
    from semantic_observation import build_semantic_state_checkpoint_contract

    catalog_map = {"TFT_TestChampion": 0}
    state = {
        "semantic_id_embedding.weight": torch.zeros(2, 16),
        "semantic_trait_embedding.weight": torch.zeros(65537, 16),
        "semantic_encoder.0.weight": torch.zeros(256, 3034),
        "semantic_encoder.0.bias": torch.zeros(256),
        "semantic_encoder.2.weight": torch.zeros(32, 256),
        "semantic_encoder.2.bias": torch.zeros(32),
        "critic_mask_encoder.weight": torch.zeros(CRITIC_MASK_EMBED_DIM, CRITIC_MASK_FEATURE_DIM),
        "critic_mask_encoder.bias": torch.zeros(CRITIC_MASK_EMBED_DIM),
    }
    payload = {
        "policy": state,
        "action_mask_contract": build_action_mask_checkpoint_contract(),
        "critic_mask_input_contract": build_critic_mask_input_checkpoint_contract(),
        "reward_contract": build_reward_checkpoint_contract(),
        "semantic_state_contract": build_semantic_state_checkpoint_contract(catalog_map),
    }

    status = validate_evaluation_checkpoint_contracts(payload, catalog_map)
    assert status["semantic_state"] == "validated"

    incomplete = dict(payload)
    incomplete["policy"] = {
        key: value for key, value in state.items()
        if key != "semantic_trait_embedding.weight"
    }
    with pytest.raises(ValueError, match="encoder semântico completo"):
        validate_evaluation_checkpoint_contracts(incomplete, catalog_map)
