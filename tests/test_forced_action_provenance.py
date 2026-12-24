import pytest
from forced_action_provenance import build_forced_action_provenance, normalize_fallback_reason, validate_forced_action_provenance

@pytest.mark.parametrize(("raw", "expected"), [
    ("preparation_timeout", "timeout"), ("viewer_backline_fallback_at_5s", "backline_positioning_fallback"),
    ("eliminated_seat", "eliminated_player"), ("no_positive_movement_reward", "no_positive_action"),
    ("forced_pass", "forced_pass"), ("forced_move_bench", "forced_move_bench"),
])
def test_known_fallback_reason_aliases_are_canonicalized(raw, expected):
    assert normalize_fallback_reason(raw) == expected

def test_unknown_fallback_reason_is_not_guessed():
    assert normalize_fallback_reason("new-runtime-cause") == "UNKNOWN"
    assert normalize_fallback_reason(None) == "UNKNOWN"

def test_fallback_separates_policy_proposal_from_execution_and_excludes_learning():
    record = build_forced_action_provenance({
        "execution_status": "fallback", "handler_applied": False, "fallback_reason": "preparation_timeout",
        "requested_action": [2, 1], "effective_action": [0, 0], "source_player_decision_sequence": 17,
    }, policy_decision={"action": [2, 1], "decision_sequence": 17}, trajectory_valid=True, optimization_valid=True)
    assert record["proposed_action"] == [2, 1] and record["requested_action"] == [2, 1]
    assert record["executed_action"] == [0, 0] and record["fallback_reason"] == "timeout"
    assert record["policy_loss_eligible"] is False and record["policy_stats_eligible"] is False
    validate_forced_action_provenance(record)

def test_forced_action_without_policy_source_does_not_fabricate_sample():
    record = build_forced_action_provenance({
        "execution_status": "forced", "fallback_reason": "eliminated_seat", "requested_action": [0],
        "effective_action": [0], "source_player_decision_sequence": 23,
    }, trajectory_valid=True, optimization_valid=False)
    assert record["policy_decision_present"] is False and record["proposed_action"] is None
    assert record["requested_action"] == [0] and record["policy_decision_sequence"] is None
    assert record["policy_loss_eligible"] is False and record["fallback_reason"] == "eliminated_player"
    validate_forced_action_provenance(record)

@pytest.mark.parametrize("source", ["forced", "fallback", "heuristic", "environment"])
def test_non_policy_action_source_is_classified_as_fallback(source):
    record = build_forced_action_provenance({"action_source": source, "requested_action": [1], "effective_action": [0]},
        policy_decision={"action": [1], "decision_sequence": 2}, trajectory_valid=True, optimization_valid=True)
    assert record["is_fallback"] is True and record["policy_loss_eligible"] is False
    validate_forced_action_provenance(record)

def test_applied_sampled_policy_action_can_be_eligible():
    record = build_forced_action_provenance({"execution_status": "applied", "handler_applied": True,
        "action_source": "policy", "requested_action": [3], "effective_action": [3]},
        policy_decision={"action": [3], "decision_sequence": 4}, trajectory_valid=True, optimization_valid=True)
    assert record["policy_loss_eligible"] is True and record["policy_stats_eligible"] is True
    validate_forced_action_provenance(record)

def test_validation_rejects_fallback_in_policy_loss():
    record = build_forced_action_provenance({"execution_status": "fallback", "fallback_reason": "forced_pass"},
        trajectory_valid=True, optimization_valid=True)
    record["policy_loss_eligible"] = True
    with pytest.raises(ValueError, match="fallback execution"): validate_forced_action_provenance(record)

def test_validation_rejects_optimizer_mask_outside_trajectory():
    record = build_forced_action_provenance({"execution_status": "applied"},
        policy_decision={"action": [1], "decision_sequence": 1}, trajectory_valid=False, optimization_valid=True)
    with pytest.raises(ValueError, match="subset"): validate_forced_action_provenance(record)

def test_rollout_buffer_masks_invalid_forced_row_from_optimizer_batches():
    import torch
    from rollout import RolloutBuffer
    buffer = RolloutBuffer(num_steps=1, num_envs=2, obs_dim=1, action_dim=1, device="cpu")
    buffer.add(obs=torch.zeros((2, 1)), actions=torch.tensor([[1], [0]]), logprobs=torch.zeros(2),
        rewards=torch.tensor([1.0, 0.5]), dones=torch.zeros(2), values=torch.zeros(2), masks_dict={},
        trajectory_valid=torch.tensor([True, True]), optimization_valid=torch.tensor([True, False]))
    batches = list(buffer.get_batches(batch_size=8))
    assert sum(batch["obs"].shape[0] for batch in batches) == 1
    assert buffer.trajectory_valid[0].tolist() == [True, True]
    assert buffer.optimization_valid[0].tolist() == [True, False]
