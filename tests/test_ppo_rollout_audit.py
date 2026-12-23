import json

import torch

from ppo_rollout_audit import append_rollout_audit, iter_rollout_transition_records


class _FakeRollout:
    ptr = 1
    num_envs = 1

    def __init__(self):
        self.actions = torch.tensor([[[0, 0, 0, 0, 0, 0]]], dtype=torch.long)
        self.rewards = torch.tensor([[0.42]], dtype=torch.float32)
        self.strategy_rewards = torch.tensor([[0.02]], dtype=torch.float32)
        self.dones = torch.tensor([[0.0]], dtype=torch.float32)
        self.trajectory_valid = torch.tensor([[True]])
        self.optimization_valid = torch.tensor([[True]])
        self.strategy_actions = torch.tensor([[2]], dtype=torch.long)
        self.event_id = "engine-a/episode/4/decision/10/player/0/action"
        self.identity = {
            "engine_instance_id": "engine-a",
            "episode_id": 4,
            "decision_sequence": 10,
            "player_decision_sequence": 10,
            "player_id": 0,
        }
        self.event = {
            "contract_id": "tft.engine.action-outcome-event",
            "contract_version": 1,
            "event_id": self.event_id,
            "engine_instance_id": "engine-a",
            "episode_id": 4,
            "player_id": 0,
            "source_player_decision_sequence": 10,
            "outcome_player_decision_sequence": 11,
            "action_type": 0,
            "action_family": "BUY",
            "handler_applied": True,
            "execution_status": "applied",
            "requested_action": [0, 0, 0, 0, 0, 0],
            "effective_action": [0, 0, 0, 0, 0, 0],
            "economic_reward": 0.01,
            "economic_interest_reward": 0.002,
            "strategic_traits_before": ["TraitA", "TraitB"],
            "gold_before": 80,
            "gold_after": 76,
        }
        self.transition = {
            "decision_identity": self.identity,
            "outcome_snapshot_identity": {
                "engine_instance_id": "engine-a",
                "episode_id": 4,
                "decision_sequence": 11,
                "player_decision_sequence": 11,
                "player_id": 0,
                "round": 1,
                "stage": 2,
            },
            "decision_hash": "a" * 64,
            "next_identity": {
                "engine_instance_id": "engine-a",
                "episode_id": 4,
                "decision_sequence": 11,
                "player_decision_sequence": 11,
                "player_id": 0,
            },
            "next_hash": "b" * 64,
            "action_outcome_event": self.event,
            "action_context": {
                "temporal_events": [{
                    "contract_id": "tft.engine.temporal-event",
                    "contract_version": 1,
                    "event_id": "temporal-a",
                    "event_type": "action_outcome",
                    "causal_event_id": self.event_id,
                    "global_sequence": 2,
                    "scope": "player",
                    "player_id": 0,
                    "delayed": False,
                    "gold_after": 76,
                }]
            },
            "reward_components": {
                "total": 0.6,
                "action": 0.2,
                "combat": 0.3,
                "placement": 0.1,
            },
        }

    def get_transition_metadata(self, step_index, env_index):
        assert (step_index, env_index) == (0, 0)
        return self.transition

    def resolve_strategy_decision_source(self, step_index, env_index):
        assert (step_index, env_index) == (0, 0)
        return (0, 0)


def test_rollout_audit_links_strategy_action_native_reward_and_causal_event(tmp_path):
    rollout = _FakeRollout()
    manifest = {
        "manifest_sha256": "c" * 64,
        "identity_sha256": "d" * 64,
        "source": {"revision": "e" * 40},
        "engine": {"artifact_sha256": "f" * 64},
        "initial_policy_state_sha256": "a" * 64,
        "seed": 42,
        "policy": {"architecture_version": 3},
    }
    records = list(iter_rollout_transition_records(
        rollout, update=7, training_run_manifest=manifest
    ))

    assert len(records) == 1
    record = records[0]
    assert record["strategy_source"]["strategy_name"] == "EMERGENCY_INVESTMENT"
    assert record["training_provenance"]["manifest_sha256"] == "c" * 64
    assert record["training_provenance"]["source_revision"] == "e" * 40
    assert record["training_provenance"]["checkpoint_hash_status"].startswith("not_computed")
    assert record["policy_update_before_optimization"] == 6
    assert record["outcome_snapshot_identity"]["decision_sequence"] == 11
    assert record["action_event_id"] == rollout.event_id
    assert record["correlation_status"] == "exact"
    assert record["execution"]["policy_action_matches_requested"] is True
    assert record["reward_components"]["total"] == 0.6
    assert record["ppo_reward_after_temporal_attribution"] == 0.42
    assert record["action_outcome_event"]["economic_interest_reward"] == 0.002
    assert "strategic_traits_before" not in record["action_outcome_event"]
    assert record["causal_temporal_outcomes"][0]["causal_event_id"] == rollout.event_id

    target = tmp_path / "strategy_reward.jsonl"
    assert append_rollout_audit(rollout, target, update=7) == 1
    exported = json.loads(target.read_text(encoding="utf-8").splitlines()[0])
    assert exported["decision_identity"] == rollout.identity
    report = target.with_suffix(".md").read_text(encoding="utf-8")
    assert "EMERGENCY_INVESTMENT | BUY | 1" in report
    assert "Native reward components" in report
