"""Contextual economic investment decisions in the native PPO action policy.

The reserve is an emergent stopping decision: PPO chooses one legal investment
or PASS from the current state, then receives a fresh native snapshot before
choosing again. There is deliberately no fixed desired-gold target.
"""
import torch

from action_contract import MASK_SHAPES
from hierarchical_rollout_contract import STRATEGY_CHOICES
from policy import ACTION_DIMS, TFTPolicy
from semantic_fixtures import semantic_policy_state


def _masks(batch_size=1):
    masks = {
        name: torch.zeros((batch_size, *shape), dtype=torch.bool)
        for name, shape in MASK_SHAPES.items()
    }
    # Exercise the three economic action classes without requiring argument
    # masks: REROLL, BUY_XP and PASS.
    masks["type_mask"][:, [1, 2, 6]] = True
    return masks


def _policy_input():
    torch.manual_seed(735)
    policy = TFTPolicy(
        obs_dim=1,
        action_dims=list(ACTION_DIMS),
        hidden_size=32,
        semantic_vocab_size=64,
    ).eval()
    obs = torch.zeros((1, 1), dtype=torch.float32)
    return policy, obs


def _type_diagnostic(policy, obs, semantic, strategy):
    with torch.no_grad():
        _, _, _, _, diagnostics = policy.get_action_and_value_with_diagnostics(
            obs,
            masks=_masks(),
            semantic_state=semantic,
            deterministic=True,
            active_strategies=torch.tensor(
                [STRATEGY_CHOICES.index(strategy)], dtype=torch.long
            ),
        )
    return next(item for item in diagnostics[0] if item["head"] == "type")


def _set_economy(semantic, *, gold, level, xp, win_streak, loss_streak,
                 stage, round_number, interest):
    numeric = semantic["numeric"]
    numeric[:, 5] = gold / 200.0
    numeric[:, 6] = level / 10.0
    numeric[:, 7] = xp / 10.0
    numeric[:, 8] = win_streak / 10.0
    numeric[:, 9] = loss_streak / 10.0
    numeric[:, 10] = gold / 200.0
    numeric[:, 11] = interest / 5.0
    numeric[:, 15] = stage / 7.0
    numeric[:, 16] = round_number / 50.0
    # A valid composition target level is factual context, not an action script.
    numeric[:, 70] = 1.0
    numeric[:, 71] = 8.0 / 10.0


def test_economic_action_distribution_uses_current_reserve_and_match_context():
    policy, obs = _policy_input()
    greed_state = semantic_policy_state(1)
    _set_economy(
        greed_state, gold=120, level=7, xp=2, win_streak=4,
        loss_streak=0, stage=4, round_number=28, interest=5,
    )
    emergency_state = semantic_policy_state(1)
    _set_economy(
        emergency_state, gold=42, level=6, xp=0, win_streak=0,
        loss_streak=5, stage=4, round_number=28, interest=4,
    )

    greed = _type_diagnostic(
        policy, obs, greed_state, "PRESERVE_WIN_STREAK"
    )
    emergency = _type_diagnostic(
        policy, obs, emergency_state, "EMERGENCY_INVESTMENT"
    )

    assert greed["mask"] == emergency["mask"]
    assert greed["logits"] != emergency["logits"]
    assert greed["probabilities"] != emergency["probabilities"]


def test_shop_candidate_policy_scores_unit_opportunity_not_slot_identity():
    policy, obs = _policy_input()
    semantic = semantic_policy_state(1)
    semantic["numeric"][:, 20] = 1.0  # Native opportunity-cost evidence is valid.
    entities = semantic["numeric"][:, 72:72 + 42 * 45].reshape(1, 42, 45)

    # Two equally available offers; the second has stronger native priority
    # and opportunity-cost evidence. No slot-specific preference is configured.
    for slot in (37, 38):
        entities[:, slot, 0] = 1.0
        entities[:, slot, 2] = 0.4
        entities[:, slot, 1] = 1.0 / 3.0
    entities[:, 37, 39] = 0.1
    entities[:, 37, 40] = 0.2
    entities[:, 37, 43] = 0.1
    entities[:, 38, 39] = 0.9
    entities[:, 38, 40] = 0.8
    entities[:, 38, 43] = 0.9

    _, shop = policy._candidate_features(obs, semantic_state=semantic)
    conditioned = torch.zeros(
        (1, policy.fusion[-2].out_features + policy.num_action_types),
        dtype=torch.float32,
    )
    with torch.no_grad():
        first = policy.shop_head[0]
        first.weight.zero_()
        first.bias.zero_()
        first.weight[0, conditioned.shape[-1] + 3] = 1.0
        first.weight[0, conditioned.shape[-1] + 5] = 1.0
        policy.shop_head[2].weight.fill_(1.0)
        policy.shop_head[2].bias.zero_()
        logits = policy._candidate_logits(policy.shop_head, conditioned, shop)

    assert logits[0, 1] > logits[0, 0]


def test_each_economic_choice_is_recomputed_from_the_next_native_state():
    policy, obs = _policy_input()
    before = semantic_policy_state(1)
    after = semantic_policy_state(1)
    _set_economy(
        before, gold=200, level=7, xp=0, win_streak=0,
        loss_streak=0, stage=5, round_number=36, interest=5,
    )
    _set_economy(
        after, gold=196, level=8, xp=0, win_streak=0,
        loss_streak=0, stage=5, round_number=36, interest=5,
    )

    first = _type_diagnostic(
        policy, obs, before, "ACCUMULATE_RESOURCES"
    )
    refreshed = _type_diagnostic(
        policy, obs, after, "ACCUMULATE_RESOURCES"
    )

    # The next decision consumes the updated gold/level facts. It is not a
    # continuation of a precomputed multi-action spending sequence.
    assert first["logits"] != refreshed["logits"]


def test_current_shop_upgrade_value_competes_with_other_economic_actions():
    policy, obs = _policy_input()
    policy.type_head.weight.data.zero_()
    policy.type_head.bias.data.zero_()
    policy.type_head.bias.data[1] = 0.25  # BUY_XP
    policy.type_head.bias.data[2] = 0.50  # REROLL
    policy.type_head.bias.data[6] = 0.10  # PASS
    # Make the existing learned shop scorer read native strategic priority.
    # Candidate feature 3 is strategic priority; it is scored identically for
    # each offer and then pooled into the BUY action-type logit.
    with torch.no_grad():
        policy.shop_head[0].weight.zero_()
        policy.shop_head[0].bias.zero_()
        policy.shop_head[0].weight[0, policy.fusion[-2].out_features + policy.num_action_types + 3] = 1.0
        policy.shop_head[2].weight.zero_()
        policy.shop_head[2].weight[0, 0] = 1.0
        policy.shop_head[2].bias.zero_()

    weak = semantic_policy_state(1)
    strong = semantic_policy_state(1)
    for state, priorities in ((weak, (0.1, 0.2)), (strong, (0.8, 0.9))):
        # Both cases retain more than the 50-gold interest cap. The policy
        # should still invest when a current upgrade outranks preservation.
        state["numeric"][:, 5] = 200.0 / 200.0
        entities = state["numeric"][:, 72:72 + 42 * 45].reshape(1, 42, 45)
        for slot, priority in zip((37, 38), priorities):
            entities[:, slot, 0] = 1.0
            entities[:, slot, 39] = priority

    masks = _masks()
    masks["type_mask"][:, 0] = True
    masks["shop_mask"][:, :2] = True
    with torch.no_grad():
        _, _, _, _, weak_diagnostics = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, semantic_state=weak, deterministic=True
        )
        _, _, _, _, strong_diagnostics = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, semantic_state=strong, deterministic=True
        )

    weak_type = next(item for item in weak_diagnostics[0] if item["head"] == "type")
    strong_type = next(item for item in strong_diagnostics[0] if item["head"] == "type")
    assert strong_type["logits"][0] > weak_type["logits"][0]
    assert strong_type["probabilities"][0] > weak_type["probabilities"][0]
    assert weak_type["logits"][0] < weak_type["logits"][1]  # BUY vs BUY_XP
    assert strong_type["logits"][0] > strong_type["logits"][1]
    assert weak_type["logits"][0] < weak_type["logits"][2]  # BUY vs REROLL
    assert strong_type["logits"][0] > strong_type["logits"][2]

    below_reserve = semantic_policy_state(1)
    below_reserve["numeric"][:, 5] = 42.0 / 200.0
    low_gold_entities = below_reserve["numeric"][:, 72:72 + 42 * 45].reshape(1, 42, 45)
    for slot, priority in zip((37, 38), (0.8, 0.9)):
        low_gold_entities[:, slot, 0] = 1.0
        low_gold_entities[:, slot, 39] = priority
    with torch.no_grad():
        _, _, _, _, low_gold_diagnostics = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, semantic_state=below_reserve, deterministic=True
        )
    low_gold_type = next(
        item for item in low_gold_diagnostics[0] if item["head"] == "type"
    )
    assert low_gold_type["logits"][0] > low_gold_type["logits"][2]


def test_untrained_shop_scorer_contributes_neutral_buy_opportunity_value():
    policy, obs = _policy_input()
    policy.type_head.weight.data.zero_()
    policy.type_head.bias.data.zero_()
    semantic = semantic_policy_state(1)
    masks = _masks()
    masks["type_mask"][:, 0] = True
    masks["shop_mask"][:, 0] = True

    with torch.no_grad():
        _, _, _, _, diagnostics = policy.get_action_and_value_with_diagnostics(
            obs, masks=masks, semantic_state=semantic, deterministic=True
        )

    action_type = next(item for item in diagnostics[0] if item["head"] == "type")
    assert action_type["logits"][0] == action_type["logits"][1] == action_type["logits"][2]


def test_shop_conditioned_buy_logprob_matches_ppo_action_replay():
    policy, obs = _policy_input()
    semantic = semantic_policy_state(1)
    entities = semantic["numeric"][:, 72:72 + 42 * 45].reshape(1, 42, 45)
    entities[:, 37, 0] = 1.0
    entities[:, 37, 39] = 0.95
    masks = _masks()
    masks["type_mask"][:, 0] = True
    masks["shop_mask"][:, 0] = True
    with torch.no_grad():
        policy.type_head.weight.zero_()
        policy.type_head.bias.zero_()
        policy.type_head.bias[0] = 2.0
        actions, sampled_logprob, _, _ = policy.get_action_and_value(
            obs, masks=masks, semantic_state=semantic, deterministic=True
        )
        replay_logprob, _, _ = policy.evaluate_actions(
            obs, actions, masks, semantic_state=semantic
        )

    assert actions[0, 0].item() == 0
    torch.testing.assert_close(sampled_logprob, replay_logprob, atol=1e-6, rtol=1e-6)


def test_policy_can_preserve_more_than_fifty_when_no_current_investment_is_available():
    policy, obs = _policy_input()
    policy.type_head.weight.data.zero_()
    policy.type_head.bias.data.zero_()
    policy.type_head.bias.data[6] = 1.0  # PASS is learned as preferable here.
    semantic = semantic_policy_state(1)
    semantic["numeric"][:, 5] = 1.0  # 200 gold, above the interest cap.
    masks = _masks()
    masks["shop_mask"].zero_()

    with torch.no_grad():
        actions, _, _, _ = policy.get_action_and_value(
            obs, masks=masks, semantic_state=semantic, deterministic=True,
            active_strategies=torch.tensor(
                [STRATEGY_CHOICES.index("ACCUMULATE_RESOURCES")], dtype=torch.long
            ),
        )

    assert actions[0, 0].item() == 6


def test_new_policy_starts_with_neutral_shop_opportunity_influence():
    policy, _ = _policy_input()
    assert torch.count_nonzero(policy.shop_head[-1].weight).item() == 0
    assert torch.count_nonzero(policy.shop_head[-1].bias).item() == 0
