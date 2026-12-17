import hashlib

import torch
import pytest

from action_contract import ACTION_DIMS, MASK_SHAPES
from hierarchical_rollout_contract import (
    HIERARCHICAL_ROLLOUT_CONTRACT_ID,
    HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
    STRATEGY_CHOICES,
    build_composition_plan_metadata,
    build_hierarchical_rollout_contract,
    validate_hierarchical_rollout_checkpoint_contract,
)
from native_ppo_input import PackedActionMaskViews
from ppo import PPOTrainer
from rollout import RolloutBuffer
from semantic_fixtures import semantic_policy_state


def _plan_identity(label):
    return hashlib.sha256(label.encode("utf-8")).hexdigest()


def _masks(batch_size):
    values = {
        name: torch.zeros((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    values["type_mask"][:, 6] = True
    return PackedActionMaskViews(torch.cat(
        [values[name].reshape(batch_size, -1) for name in MASK_SHAPES], dim=1
    ))


def _hierarchical_row(step):
    batch = 2
    strategy_actions = torch.full((batch,), -1, dtype=torch.long)
    strategy_logprobs = torch.zeros(batch)
    strategy_logits = torch.zeros(batch, len(STRATEGY_CHOICES))
    strategy_probabilities = torch.zeros(batch, len(STRATEGY_CHOICES))
    strategy_masks = torch.zeros(batch, len(STRATEGY_CHOICES), dtype=torch.bool)
    decision_valid = torch.zeros(batch, dtype=torch.bool)
    active = torch.tensor([0 if step < 2 else 1, 2 if step >= 4 else 1], dtype=torch.long)
    previous = torch.tensor(
        [-1, -1] if step == 0 else [0 if step <= 2 else 1, 2 if step >= 5 else 1],
        dtype=torch.long,
    )
    strategy_transition = torch.zeros(batch, dtype=torch.bool)

    if step == 0:
        strategy_actions[:] = torch.tensor([0, 1])
        strategy_logprobs[:] = torch.tensor([-0.1, -0.2])
        strategy_masks[:] = True
        strategy_probabilities[:] = 1.0 / len(STRATEGY_CHOICES)
        decision_valid[:] = True
        strategy_transition[:] = True
    elif step == 2:
        strategy_actions[0] = 1
        strategy_logprobs[0] = -0.3
        strategy_masks[0] = True
        strategy_probabilities[0] = 1.0 / len(STRATEGY_CHOICES)
        decision_valid[0] = True
        active[0] = 1
        strategy_transition[0] = True
    elif step == 4:
        strategy_actions[1] = 2
        strategy_logprobs[1] = -0.4
        strategy_masks[1] = True
        strategy_probabilities[1] = 1.0 / len(STRATEGY_CHOICES)
        decision_valid[1] = True
        active[1] = 2
        strategy_transition[1] = True

    plan_ids = [_plan_identity("composition-a"), _plan_identity("composition-b")]
    plan_versions = torch.tensor([1, 1], dtype=torch.long)
    target_levels = torch.tensor([8, 7], dtype=torch.long)
    plan_transition = torch.zeros(batch, dtype=torch.bool)
    if step == 0:
        plan_transition[:] = True
    if step >= 3:
        plan_ids[1] = _plan_identity("composition-b-revised")
        plan_versions[1] = 2
        target_levels[1] = 8
        if step == 3:
            plan_transition[1] = True

    return {
        "contract_id": HIERARCHICAL_ROLLOUT_CONTRACT_ID,
        "contract_version": HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
        "strategy_actions": strategy_actions,
        "strategy_logprobs": strategy_logprobs,
        "strategy_logits": strategy_logits,
        "strategy_probabilities": strategy_probabilities,
        "strategy_masks": strategy_masks,
        "strategy_context": torch.tensor([[step / 10.0, 0.25], [step / 20.0, -0.5]]),
        "strategy_novelty": torch.tensor([step / 100.0, step / 200.0]),
        "strategy_boundary_reason": torch.tensor(
            [1 if step == 0 else 2 if step == 2 else 0,
             1 if step == 0 else 4 if step == 4 else 0],
            dtype=torch.long,
        ),
        "strategy_decision_valid": decision_valid,
        "active_strategies": active,
        "active_composition_features": torch.full((batch, 16), float(step + 1)),
        "active_target_levels": torch.tensor([8, 7], dtype=torch.long),
        "target_level_actions": torch.full((batch,), -1, dtype=torch.long),
        "target_level_logprobs": torch.zeros(batch),
        "target_level_logits": torch.zeros(batch, 10),
        "target_level_probabilities": torch.zeros(batch, 10),
        "target_level_masks": torch.zeros(batch, 10, dtype=torch.bool),
        "target_level_decision_valid": torch.zeros(batch, dtype=torch.bool),
        "previous_strategies": previous,
        "composition_plan_identities": plan_ids,
        "composition_plan_versions": plan_versions,
        "target_levels": target_levels,
        "plan_transition": plan_transition,
        "strategy_transition": strategy_transition,
    }


def _make_rollout():
    rollout = RolloutBuffer(
        num_steps=5, num_envs=2, obs_dim=1, action_dim=len(ACTION_DIMS), device="cpu",
        recurrent_hidden_size=16,
    )
    for step in range(5):
        obs = torch.full((2, 1), float(step))
        actions = torch.zeros((2, len(ACTION_DIMS)), dtype=torch.long)
        actions[:, 0] = 6
        rewards = torch.tensor([step + 1.0, 2.0 * (step + 1.0)])
        dones = torch.zeros(2)
        values = torch.zeros(2)
        semantic = semantic_policy_state(2)
        rollout.add(
            obs, actions, torch.zeros(2), rewards, dones, values, _masks(2),
            semantic_state=semantic,
            trajectory_valid=torch.ones(2, dtype=torch.bool),
            optimization_valid=torch.ones(2, dtype=torch.bool),
            recurrent_state=torch.full((2, 16), float(step)),
            episode_start=torch.tensor([step == 0, step == 0], dtype=torch.bool),
            hierarchical_decision=_hierarchical_row(step),
        )
    return rollout


def test_hierarchical_rollout_round_trips_through_contiguous_batches_without_padding():
    rollout = _make_rollout()
    batches = list(rollout.get_recurrent_batches(batch_size=4, sequence_length=2))

    lengths = sorted(batch["obs"].shape[0] for batch in batches)
    assert lengths == [1, 2, 2]
    assert all(batch["loss_mask"].all() for batch in batches)

    rows = {}
    for batch in batches:
        for time_index in range(batch["obs"].shape[0]):
            for batch_agent_index in range(batch["obs"].shape[1]):
                step = int(batch["obs"][time_index, batch_agent_index, 0].item())
                agent_index = int(batch["agent_indices"][batch_agent_index].item())
                if time_index == 0:
                    torch.testing.assert_close(
                        batch["recurrent_state"][batch_agent_index],
                        torch.full((16,), float(step)),
                    )
                identity = batch["composition_plan_identities"][time_index][batch_agent_index]
                rows[(step, agent_index)] = {
                    "strategy": int(batch["active_strategies"][time_index, batch_agent_index].item()),
                    "active_composition": batch["active_composition_features"][time_index, batch_agent_index].clone(),
                    "active_target_level": int(batch["active_target_levels"][time_index, batch_agent_index].item()),
                    "decision": bool(batch["strategy_decision_valid"][time_index, batch_agent_index].item()),
                    "plan": identity,
                    "version": int(batch["composition_plan_versions"][time_index, batch_agent_index].item()),
                    "target": int(batch["target_levels"][time_index, batch_agent_index].item()),
                    "strategy_transition": bool(batch["strategy_transition"][time_index, batch_agent_index].item()),
                    "plan_transition": bool(batch["plan_transition"][time_index, batch_agent_index].item()),
                    "mask": batch["strategy_masks"][time_index, batch_agent_index].clone(),
                    "strategy_probabilities": batch["strategy_probabilities"][time_index, batch_agent_index].clone(),
                    "strategy_context": batch["strategy_context"][time_index, batch_agent_index].clone(),
                    "strategy_novelty": float(batch["strategy_novelty"][time_index, batch_agent_index].item()),
                    "boundary_reason": int(batch["strategy_boundary_reason"][time_index, batch_agent_index].item()),
                }

    assert len(rows) == 10
    assert rows[(0, 0)]["strategy"] == 0
    torch.testing.assert_close(rows[(0, 0)]["active_composition"], torch.ones(16))
    torch.testing.assert_close(rows[(4, 1)]["active_composition"], torch.full((16,), 5.0))
    assert rows[(0, 0)]["active_target_level"] == 8
    assert rows[(4, 1)]["active_target_level"] == 7
    torch.testing.assert_close(
        rows[(0, 0)]["strategy_probabilities"],
        torch.full((len(STRATEGY_CHOICES),), 1.0 / len(STRATEGY_CHOICES)),
    )
    assert rows[(1, 0)]["strategy_probabilities"].sum().item() == 0.0
    assert rows[(1, 0)]["strategy"] == 0
    assert rows[(2, 0)]["strategy"] == 1
    assert rows[(2, 0)]["decision"] is True
    assert rows[(2, 0)]["strategy_transition"] is True
    assert rows[(3, 1)]["plan"] == _plan_identity("composition-b-revised")
    assert rows[(3, 1)]["version"] == 2
    assert rows[(3, 1)]["target"] == 8
    assert rows[(3, 1)]["plan_transition"] is True
    assert rows[(4, 1)]["strategy"] == 2
    assert rows[(4, 1)]["decision"] is True
    assert rows[(4, 1)]["strategy_transition"] is True
    assert rows[(4, 1)]["mask"].all()
    torch.testing.assert_close(rows[(3, 1)]["strategy_context"], torch.tensor([0.15, -0.5]))
    assert rows[(2, 0)]["boundary_reason"] == 2
    assert rows[(4, 1)]["boundary_reason"] == 4
    assert rows[(3, 1)]["boundary_reason"] == 0
    assert abs(rows[(3, 1)]["strategy_novelty"] - 0.015) < 1e-6


@pytest.mark.parametrize("boundary_reason", [5, 6, 7])
def test_rollout_accepts_native_strategy_boundary_reason_codes(boundary_reason):
    rollout = RolloutBuffer(
        num_steps=1, num_envs=2, obs_dim=1, action_dim=len(ACTION_DIMS), device="cpu",
        recurrent_hidden_size=16,
    )
    decision = _hierarchical_row(1)
    decision["strategy_actions"][0] = 0
    decision["strategy_logprobs"][0] = -0.25
    decision["strategy_logits"][0].zero_()
    decision["strategy_probabilities"][0] = 1.0 / len(STRATEGY_CHOICES)
    decision["strategy_masks"][0] = True
    decision["strategy_decision_valid"][0] = True
    decision["strategy_boundary_reason"][0] = boundary_reason
    decision["active_strategies"][0] = 0
    decision["target_level_actions"][0] = 8
    decision["target_level_logprobs"][0] = -0.5
    decision["target_level_masks"][0, 5:] = True
    decision["target_level_probabilities"][0, 5:] = 0.2
    decision["target_level_decision_valid"][0] = True
    decision["active_target_levels"][0] = 8

    rollout.add(
        torch.zeros(2, 1),
        torch.tensor([[6, 0, 0, 0, 0, 0], [6, 0, 0, 0, 0, 0]], dtype=torch.long),
        torch.zeros(2), torch.zeros(2), torch.zeros(2), torch.zeros(2), _masks(2),
        semantic_state=semantic_policy_state(2),
        trajectory_valid=torch.ones(2, dtype=torch.bool),
        optimization_valid=torch.ones(2, dtype=torch.bool),
        recurrent_state=torch.zeros(2, 16),
        episode_start=torch.zeros(2, dtype=torch.bool),
        hierarchical_decision=decision,
    )
    assert rollout.strategy_decision_valid[0, 0]
    assert rollout.strategy_boundary_reason[0, 0].item() == boundary_reason
    assert rollout.target_level_decision_valid[0, 0]
    assert rollout.target_level_actions[0, 0].item() == 8
    assert rollout.active_target_levels[0, 0].item() == 8


def test_strategy_segment_gae_attributes_rewards_until_next_strategy_decision():
    rollout = _make_rollout()
    rollout.compute_returns_and_advantages(
        torch.zeros(2), torch.zeros(2), gamma=0.5, gae_lambda=0.5,
        next_state_valid=torch.ones(2, dtype=torch.bool),
    )

    assert torch.isfinite(rollout.strategy_advantages).all()
    assert rollout.strategy_advantages[0, 0] < rollout.strategy_advantages[2, 0]
    assert rollout.strategy_advantages[1, 0] == 0
    assert rollout.strategy_advantages[3, 0] == 0
    assert rollout.strategy_advantages[4, 0] == 0
    assert rollout.strategy_advantages[0, 1] > 0
    assert rollout.strategy_advantages[4, 1] > 0
    assert rollout.strategy_returns[0, 0] == rollout.strategy_advantages[0, 0]


class _HierarchicalPolicy(torch.nn.Module):
    """Small recurrent policy used to verify strategic-loss BPTT end to end."""

    def __init__(self):
        super().__init__()
        self.action_bias = torch.nn.Parameter(torch.tensor(0.05))
        self.value_bias = torch.nn.Parameter(torch.tensor(0.0))
        self.strategy_gru = torch.nn.GRUCell(1, 16)
        self.strategy_head = torch.nn.Linear(16, len(STRATEGY_CHOICES))

    def evaluate_actions(
        self, obs, actions, masks, semantic_state=None, validate_semantic_finite=True,
        recurrent_state=None, episode_start=None, return_recurrent_state=False,
        return_recurrent_features=False, active_strategies=None,
        active_composition_features=None, active_target_levels=None,
    ):
        shape = obs.shape[:2] if obs.ndim == 3 else (obs.shape[0],)
        logprobs = self.action_bias.expand(shape)
        entropy = torch.ones(shape, device=obs.device)
        values = self.value_bias.expand(shape)
        result = (logprobs, entropy, values)
        if return_recurrent_state:
            result = (*result, recurrent_state)
        if return_recurrent_features:
            features_shape = (*shape, 16)
            result = (*result, torch.zeros(features_shape, device=obs.device))
        return result

    def evaluate_strategy_actions(
        self, obs, strategy_actions, strategy_masks, *, decision_valid,
        previous_strategies, composition_plan_versions, target_levels,
        composition_plan_identities, semantic_state, recurrent_state, episode_start,
        recurrent_features=None, strategy_context=None,
        composition_actions=None, composition_decision_valid=None,
        target_level_actions=None, target_level_decision_valid=None, target_level_masks=None,
        active_composition_features=None,
    ):
        if obs.ndim != 3 or recurrent_state is None or episode_start is None:
            raise ValueError("Strategic BPTT requires ordered [time, agents] sequences.")
        time_steps, agents = obs.shape[:2]
        hidden = recurrent_state
        logprobs, entropies = [], []
        for time_index in range(time_steps):
            hidden = hidden * (~episode_start[time_index]).to(obs.dtype).unsqueeze(-1)
            hidden = self.strategy_gru(obs[time_index], hidden)
            logits = self.strategy_head(hidden)
            valid = decision_valid[time_index]
            safe_mask = strategy_masks[time_index].clone()
            safe_mask[~valid, 0] = True
            logits = logits.masked_fill(~safe_mask, torch.finfo(logits.dtype).min)
            distribution = torch.distributions.Categorical(logits=logits)
            selected = strategy_actions[time_index].clamp_min(0)
            logprobs.append(torch.where(valid, distribution.log_prob(selected), 0.0))
            entropies.append(torch.where(valid, distribution.entropy(), 0.0))
        return {
            "logprobs": torch.stack(logprobs),
            "entropy": torch.stack(entropies),
        }


def test_strategy_gae_cuts_credit_at_episode_start_without_relying_on_done_bit():
    rollout = RolloutBuffer(4, 1, 1, len(ACTION_DIMS), "cpu", recurrent_hidden_size=8)
    for step in range(4):
        decision = step in (0, 2)
        active = 0 if step < 2 else 1
        previous = -1 if step in (0, 2) else (0 if step == 1 else 1)
        action = active if decision else -1
        strategy_mask = torch.zeros((1, len(STRATEGY_CHOICES)), dtype=torch.bool)
        if decision:
            strategy_mask[:] = True
        payload = {
            "contract_id": HIERARCHICAL_ROLLOUT_CONTRACT_ID,
            "contract_version": HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
            "strategy_actions": torch.tensor([action]),
            "strategy_logprobs": torch.tensor([-0.1 if decision else 0.0]),
            "strategy_masks": strategy_mask,
            "strategy_decision_valid": torch.tensor([decision]),
            "active_strategies": torch.tensor([active]),
            "previous_strategies": torch.tensor([previous]),
            "composition_plan_identities": [None],
            "composition_plan_versions": torch.tensor([-1]),
            "target_levels": torch.tensor([-1]),
            "plan_transition": torch.tensor([False]),
            "strategy_transition": torch.tensor([decision]),
        }
        actions = torch.zeros((1, len(ACTION_DIMS)), dtype=torch.long)
        actions[:, 0] = 6
        rollout.add(
            torch.full((1, 1), float(step)), actions, torch.zeros(1),
            torch.tensor([1.0 if step == 0 else 2.0 if step == 1 else 100.0]),
            torch.zeros(1), torch.tensor([20.0 if step == 2 else 0.0]), _masks(1),
            semantic_state=semantic_policy_state(1),
            episode_start=torch.tensor([step in (0, 2)]),
            hierarchical_decision=payload,
        )

    rollout.compute_returns_and_advantages(
        torch.tensor([1000.0]), torch.zeros(1), gamma=0.5, gae_lambda=0.5,
        next_state_valid=torch.ones(1, dtype=torch.bool),
    )
    # The first strategic decision owns only rewards from episode one (1 + .5*2).
    # The reset row's reward and the next episode's bootstrap cannot leak backward.
    torch.testing.assert_close(rollout.strategy_advantages[0, 0], torch.tensor(2.0))
    torch.testing.assert_close(rollout.advantages[1, 0], torch.tensor(2.0))
    assert rollout.strategy_advantages[2, 0] > rollout.strategy_advantages[0, 0]


def test_temporal_strategy_credit_resolves_latest_decision_within_episode():
    rollout = _make_rollout()

    assert rollout.resolve_strategy_decision_source(3, 1) == (0, 1)
    assert rollout.resolve_strategy_decision_source(4, 1) == (4, 1)
    assert rollout.resolve_strategy_decision_source(4, 0) == (2, 0)


def test_ppo_update_optimizes_sparse_strategic_decisions_with_separate_loss_mask():
    rollout = _make_rollout()
    rollout.compute_returns_and_advantages(
        torch.zeros(2), torch.zeros(2), gamma=0.99, gae_lambda=0.95,
        next_state_valid=torch.ones(2, dtype=torch.bool),
    )
    policy = _HierarchicalPolicy()
    optimizer = torch.optim.Adam(policy.parameters(), lr=1e-3)
    trainer = PPOTrainer(policy, optimizer, target_kl=None)

    metrics = trainer.update(rollout, batch_size=4, epochs=1)

    assert metrics["optimizer_steps"] > 0
    assert policy.strategy_head.weight.grad is not None
    assert torch.isfinite(policy.strategy_head.weight.grad).all()
    assert policy.strategy_gru.weight_hh.grad is not None
    assert torch.isfinite(policy.strategy_gru.weight_hh.grad).all()
    assert policy.strategy_gru.weight_hh.grad.abs().sum() > 0


def test_rollout_rejects_strategy_choice_outside_its_mask():
    rollout = RolloutBuffer(1, 2, 1, len(ACTION_DIMS), "cpu", recurrent_hidden_size=16)
    payload = _hierarchical_row(0)
    payload["strategy_masks"][0].zero_()
    with torch.no_grad():
        payload["strategy_masks"][0, 1] = True
    actions = torch.zeros((2, len(ACTION_DIMS)), dtype=torch.long)
    actions[:, 0] = 6
    with pytest.raises(ValueError, match="enabled by its strategy mask"):
        rollout.add(
            torch.zeros(2, 1), actions, torch.zeros(2), torch.zeros(2), torch.zeros(2),
            torch.zeros(2), _masks(2), semantic_state=semantic_policy_state(2),
            trajectory_valid=torch.ones(2, dtype=torch.bool),
            optimization_valid=torch.ones(2, dtype=torch.bool),
            episode_start=torch.ones(2, dtype=torch.bool),
            hierarchical_decision=payload,
        )
    assert rollout.ptr == 0


def test_rollout_rejects_strategy_change_without_a_decision_transition():
    rollout = RolloutBuffer(2, 2, 1, len(ACTION_DIMS), "cpu", recurrent_hidden_size=16)
    actions = torch.zeros((2, len(ACTION_DIMS)), dtype=torch.long)
    actions[:, 0] = 6
    common = {
        "semantic_state": semantic_policy_state(2),
        "trajectory_valid": torch.ones(2, dtype=torch.bool),
        "optimization_valid": torch.ones(2, dtype=torch.bool),
    }
    rollout.add(
        torch.zeros(2, 1), actions, torch.zeros(2), torch.zeros(2), torch.zeros(2),
        torch.zeros(2), _masks(2), episode_start=torch.ones(2, dtype=torch.bool),
        hierarchical_decision=_hierarchical_row(0), **common,
    )
    invalid = _hierarchical_row(1)
    invalid["active_strategies"][0] = 1
    invalid["previous_strategies"][0] = 0
    with pytest.raises(ValueError, match="strategy_transition must exactly mark"):
        rollout.add(
            torch.ones(2, 1), actions, torch.zeros(2), torch.zeros(2), torch.zeros(2),
            torch.zeros(2), _masks(2), episode_start=torch.zeros(2, dtype=torch.bool),
            hierarchical_decision=invalid, **common,
        )


def test_unknown_plan_and_target_level_are_explicit_not_fabricated():
    rollout = RolloutBuffer(1, 2, 1, len(ACTION_DIMS), "cpu", recurrent_hidden_size=16)
    payload = {
        "contract_id": HIERARCHICAL_ROLLOUT_CONTRACT_ID,
        "contract_version": HIERARCHICAL_ROLLOUT_CONTRACT_VERSION,
        "strategy_actions": torch.full((2,), -1, dtype=torch.long),
        "strategy_logprobs": torch.zeros(2),
        "strategy_masks": torch.zeros(2, len(STRATEGY_CHOICES), dtype=torch.bool),
        "strategy_decision_valid": torch.zeros(2, dtype=torch.bool),
        "active_strategies": torch.full((2,), -1, dtype=torch.long),
        "previous_strategies": torch.full((2,), -1, dtype=torch.long),
        "composition_plan_identities": [None, None],
        "composition_plan_versions": torch.full((2,), -1, dtype=torch.long),
        "target_levels": torch.tensor([7, -1], dtype=torch.long),
        "plan_transition": torch.zeros(2, dtype=torch.bool),
        "strategy_transition": torch.zeros(2, dtype=torch.bool),
    }
    actions = torch.zeros((2, len(ACTION_DIMS)), dtype=torch.long)
    actions[:, 0] = 6
    rollout.add(
        torch.zeros(2, 1), actions, torch.zeros(2), torch.zeros(2), torch.zeros(2),
        torch.zeros(2), _masks(2), semantic_state=semantic_policy_state(2),
        episode_start=torch.ones(2, dtype=torch.bool), hierarchical_decision=payload,
    )
    assert torch.equal(rollout.target_levels[0], torch.tensor([7, -1], dtype=torch.long))
    assert rollout.composition_plan_identities[0] == [None, None]


def test_checkpoint_rollout_contract_explicitly_migrates_action_only_checkpoints():
    assert validate_hierarchical_rollout_checkpoint_contract(None, {"actor.weight": torch.zeros(1)}) == "legacy_action_only"
    contract = build_hierarchical_rollout_contract()
    assert validate_hierarchical_rollout_checkpoint_contract(contract, {}) == "current"
    try:
        validate_hierarchical_rollout_checkpoint_contract(None, {"strategy_head.weight": torch.zeros(1)})
    except ValueError as exc:
        assert "missing hierarchical_rollout_contract" in str(exc)
    else:
        raise AssertionError("strategic checkpoints must declare the hierarchical rollout contract")


def test_composition_plan_metadata_is_projected_from_native_provenance():
    semantic_identities = [
        {
            "strategic_owner_provenance": {
                "active_composition_valid": True,
                "active_composition_id": "native-composition-alpha",
                "active_composition_version": 4,
                "composition_target_level_valid": True,
                # Evidence freshness gates the policy feature, not the fact that
                # this selected plan and its revision existed in the snapshot.
                "composition_target_level_evidence_current": False,
                "composition_target_level": 8,
                "composition_target_level_plan_version": 3,
            }
        },
        {
            "strategic_owner_provenance": {
                "active_composition_valid": False,
                "active_composition_id": None,
                "active_composition_version": 0,
                "composition_target_level_valid": False,
                "composition_target_level": 0,
                "composition_target_level_plan_version": 0,
            }
        },
    ]

    identities, versions, targets = build_composition_plan_metadata(semantic_identities)

    assert identities == [_plan_identity("native-composition-alpha"), None]
    assert versions == [(4 << 32) | 3, -1]
    assert targets == [8, -1]
