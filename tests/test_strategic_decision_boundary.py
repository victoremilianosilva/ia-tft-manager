import torch

from strategic_decision_boundary import (
    STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY,
    STRATEGY_BOUNDARY_COMPOSITION_CANDIDATE_INVALIDATED,
    STRATEGY_BOUNDARY_ENTITY_CHANGE,
    STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD,
    STRATEGY_BOUNDARY_INITIAL,
    STRATEGY_BOUNDARY_NONE,
    STRATEGY_BOUNDARY_PLAN_REVISION,
    STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE,
    apply_strategy_decision,
    build_strategy_context,
    compute_strategy_decision_boundary,
    include_plan_revision_boundary,
)


def _evidence(batch=2, width=4, slots=3):
    numeric = torch.zeros(batch, width)
    champions = torch.zeros(batch, slots, dtype=torch.long)
    traits = torch.zeros(batch, slots, 2, dtype=torch.long)
    return numeric, champions, traits


def _boundary(valid, active, accumulator, current, previous, champions, old_champions, traits, old_traits):
    return compute_strategy_decision_boundary(
        transition_valid=valid,
        active_strategies=active,
        novelty_accumulator=accumulator,
        current_numeric=current,
        previous_numeric=previous,
        current_champion_ids=champions,
        previous_champion_ids=old_champions,
        current_trait_ids=traits,
        previous_trait_ids=old_traits,
    )


def test_first_strategic_decision_is_immediate_and_does_not_require_a_warmup():
    numeric, champions, traits = _evidence()
    boundary, accumulated, _, reason = _boundary(
        torch.tensor([True, True]),
        torch.tensor([-1, 2]),
        torch.zeros(2),
        numeric, numeric, champions, champions, traits, traits,
    )
    assert boundary.tolist() == [True, False]
    assert accumulated.tolist() == [0.0, 0.0]
    assert reason.tolist() == [STRATEGY_BOUNDARY_INITIAL, STRATEGY_BOUNDARY_NONE]


def test_small_semantic_changes_accumulate_until_a_boundary_then_reset():
    previous, champions, traits = _evidence(batch=1)
    active = torch.tensor([1])
    accumulator = torch.zeros(1)
    valid = torch.tensor([True])
    current = previous.clone()
    current[:, 0] = 0.02
    boundary, accumulator, _, reason = _boundary(
        valid, active, accumulator, current, previous, champions, champions, traits, traits
    )
    assert not boundary.item()
    assert accumulator.item() > 0.0
    assert reason.item() == STRATEGY_BOUNDARY_NONE

    current[:, 0] = 0.20
    boundary, accumulator, _, reason = _boundary(
        valid, active, accumulator, current, previous, champions, champions, traits, traits
    )
    assert boundary.item()
    assert accumulator.item() == 0.0
    assert reason.item() == STRATEGY_BOUNDARY_ACCUMULATED_NOVELTY


def test_large_entity_change_triggers_urgent_re_evaluation_without_strategy_command():
    numeric, champions, traits = _evidence(batch=1)
    changed = champions.clone()
    changed[0, 1] = 17
    boundary, _, _, reason = _boundary(
        torch.tensor([True]), torch.tensor([3]), torch.zeros(1),
        numeric, numeric, changed, champions, traits, traits,
    )
    assert boundary.item()
    assert reason.item() == STRATEGY_BOUNDARY_ENTITY_CHANGE
    # The boundary only authorizes a new PPO choice; it never selects a posture.


def test_stable_evidence_does_not_repeatedly_reopen_strategy_decisions():
    numeric, champions, traits = _evidence(batch=1)
    boundary, accumulator, _, reason = _boundary(
        torch.tensor([True]), torch.tensor([0]), torch.zeros(1),
        numeric, numeric, champions, champions, traits, traits,
    )
    assert not boundary.item()
    assert reason.item() == STRATEGY_BOUNDARY_NONE
    for _ in range(8):
        boundary, accumulator, _, reason = _boundary(
            torch.tensor([True]), torch.tensor([0]), accumulator,
            numeric, numeric, champions, champions, traits, traits,
        )
        assert not boundary.item()
        assert reason.item() == STRATEGY_BOUNDARY_NONE


def test_native_plan_revision_forces_a_fresh_strategic_decision():
    boundary = torch.tensor([False, True, False])
    reasons = torch.tensor([
        STRATEGY_BOUNDARY_NONE,
        STRATEGY_BOUNDARY_ENTITY_CHANGE,
        STRATEGY_BOUNDARY_NONE,
    ], dtype=torch.long)
    plan_transition = torch.tensor([True, True, False])

    decision_valid, merged_reasons = include_plan_revision_boundary(
        boundary, reasons, plan_transition
    )

    assert decision_valid.tolist() == [True, True, False]
    assert merged_reasons.tolist() == [
        STRATEGY_BOUNDARY_PLAN_REVISION,
        STRATEGY_BOUNDARY_ENTITY_CHANGE,
        STRATEGY_BOUNDARY_NONE,
    ]


def test_strategy_context_encodes_active_age_and_recent_outcome():
    context = build_strategy_context(
        torch.tensor([0, 128, 512], dtype=torch.long),
        torch.tensor([0.0, 0.5, -0.75], dtype=torch.float32),
    )
    assert context.shape == (3, 2)
    assert context[0, 0] == 0.0
    assert context[1, 0] == 1.0
    torch.testing.assert_close(context[:, 1], torch.tensor([0.0, 0.5, -0.75]))


def test_sub_deadband_observation_noise_does_not_accumulate_into_repeated_boundaries():
    previous, champions, traits = _evidence(batch=1)
    active = torch.tensor([2])
    accumulator = torch.zeros(1)
    valid = torch.tensor([True])
    for noise in (0.001, -0.001, 0.0015, -0.0015, 0.0005, -0.0005):
        current = previous.clone()
        current[:, 0] = noise
        boundary, accumulator, _, reason = _boundary(
            valid, active, accumulator, current, previous, champions, champions, traits, traits
        )
        assert not boundary.item()
        assert accumulator.item() == 0.0
        assert reason.item() == STRATEGY_BOUNDARY_NONE
        previous = current


def test_active_strategy_is_maintained_between_boundaries_and_switches_only_on_boundary():
    active = torch.tensor([2, 4, 1], dtype=torch.long)
    sampled = torch.tensor([0, 3, 2], dtype=torch.long)
    boundary = torch.tensor([False, True, False])
    updated = apply_strategy_decision(active, sampled, boundary)
    assert updated.tolist() == [2, 3, 1]


def test_large_numeric_evidence_change_uses_urgent_re_evaluation_reason():
    previous, champions, traits = _evidence(batch=1)
    current = previous.clone()
    current[:, 0] = 0.8
    boundary, _, novelty, reason = _boundary(
        torch.tensor([True]), torch.tensor([2]), torch.zeros(1),
        current, previous, champions, champions, traits, traits,
    )
    assert boundary.item()
    assert novelty.item() >= 0.12
    assert reason.item() == STRATEGY_BOUNDARY_URGENT_NUMERIC_CHANGE


def test_shop_offer_changes_do_not_force_a_strategy_boundary_on_every_shop_action():
    numeric = torch.zeros(1, 4)
    champions = torch.zeros(1, 42, dtype=torch.long)
    traits = torch.zeros(1, 42, 2, dtype=torch.long)
    changed_shop = champions.clone()
    changed_shop[0, 40] = 99
    boundary, _, _, reason = _boundary(
        torch.tensor([True]), torch.tensor([2]), torch.zeros(1),
        numeric, numeric, changed_shop, champions, traits, traits,
    )
    assert not boundary.item()
    assert reason.item() == STRATEGY_BOUNDARY_NONE



def test_crossing_50_gold_reopens_strategy_once_without_forcing_spend():
    previous = torch.zeros(2, 8)
    current = previous.clone()
    previous[:, 5] = torch.tensor([49.0 / 200.0, 51.0 / 200.0])
    current[:, 5] = torch.tensor([50.0 / 200.0, 49.0 / 200.0])
    champions = torch.zeros(2, 3, dtype=torch.long)
    traits = torch.zeros(2, 3, 2, dtype=torch.long)

    boundary, accumulated, _, reason = _boundary(
        torch.tensor([True, True]),
        torch.tensor([1, 2]),
        torch.zeros(2),
        current,
        previous,
        champions,
        champions,
        traits,
        traits,
    )

    # Both entering and leaving the 50+ reserve zone reopen the policy.
    assert boundary.tolist() == [True, True]
    assert reason.tolist() == [
        STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD,
        STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD,
    ]
    assert accumulated.tolist() == [0.0, 0.0]


def test_gold_above_50_does_not_reopen_strategy_on_every_action():
    previous = torch.zeros(1, 8)
    current = previous.clone()
    previous[:, 5] = 50.0 / 200.0
    current[:, 5] = 55.0 / 200.0
    champions = torch.zeros(1, 3, dtype=torch.long)
    traits = torch.zeros(1, 3, 2, dtype=torch.long)

    boundary, _, _, reason = _boundary(
        torch.tensor([True]),
        torch.tensor([1]),
        torch.zeros(1),
        current,
        previous,
        champions,
        champions,
        traits,
        traits,
    )

    assert not boundary.item()
    assert reason.item() == STRATEGY_BOUNDARY_NONE



def test_each_additional_10_gold_surplus_band_reopens_economic_review():
    previous = torch.zeros(1, 8)
    current = previous.clone()
    previous[:, 5] = 59.0 / 200.0
    current[:, 5] = 60.0 / 200.0
    champions = torch.zeros(1, 3, dtype=torch.long)
    traits = torch.zeros(1, 3, 2, dtype=torch.long)

    boundary, _, _, reason = _boundary(
        torch.tensor([True]),
        torch.tensor([1]),
        torch.zeros(1),
        current,
        previous,
        champions,
        champions,
        traits,
        traits,
    )

    assert boundary.item()
    assert reason.item() == STRATEGY_BOUNDARY_GOLD_INVESTMENT_THRESHOLD



def test_invalidated_composition_candidate_reopens_decision_without_plan_revision():
    decision_valid = torch.tensor([False, False])
    reasons = torch.tensor([STRATEGY_BOUNDARY_NONE, STRATEGY_BOUNDARY_ENTITY_CHANGE])
    plan_transition = torch.tensor([False, False])
    candidate_invalidated = torch.tensor([True, False])

    updated_valid, updated_reasons = include_plan_revision_boundary(
        decision_valid,
        reasons,
        plan_transition,
        candidate_identity_invalidated=candidate_invalidated,
    )

    assert updated_valid.tolist() == [True, False]
    assert updated_reasons.tolist() == [
        STRATEGY_BOUNDARY_COMPOSITION_CANDIDATE_INVALIDATED,
        STRATEGY_BOUNDARY_ENTITY_CHANGE,
    ]
    assert not plan_transition.any()
