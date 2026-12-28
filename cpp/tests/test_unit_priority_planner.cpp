#include "composition_intelligence/UnitPriorityPlanner.hpp"

#include <algorithm>
#include <cassert>
#include <iostream>

using namespace tft::composition_intelligence;

namespace {
CompositionCandidate comp() {
    CompositionCandidate c;
    c.composition_id = "comp-A";
    c.set_id = "18";
    c.target_board_size = 8;
    c.main_carry_id = 1;
    c.units = {
        {1, UnitRole::MainCarry, true, 100},
        {2, UnitRole::Frontline, true, 90},
        {3, UnitRole::Support, false, 60}
    };
    return c;
}
UnitPriorityContext context(const ActiveComposition& active) {
    UnitPriorityContext c;
    c.composition_id = active.candidate.composition_id;
    c.composition_version = active.version;
    return c;
}
void resolves_keep_upgrade_seek_and_version() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{1, 3, 1, true, {}}, {2, 1, 1, true, {}}};
    ctx.evidence = {{1, 0.8, 0.7, 0.9, 2}, {2, 0.7, 0.8, 0.9, 0}};
    UnitPriorityPlanner planner;
    auto result = planner.resolve(active, ctx);
    assert(!result.stale && result.units.size() == 3);
    bool keep=false, upgrade=false, seek=false;
    for (const auto& unit : result.units) {
        keep |= unit.champion_id == 2 && unit.intent == UnitIntent::Keep;
        upgrade |= unit.champion_id == 1 && unit.intent == UnitIntent::Upgrade && unit.target_star == 2;
        seek |= unit.champion_id == 3 && unit.intent == UnitIntent::Seek;
    }
    assert(keep && upgrade && seek);
    auto stale = ctx;
    stale.composition_version++;
    assert(planner.resolve(active, stale).stale);
}
void observed_board_slots_survive_unit_aggregation() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.include_audit_positions = true;
    ctx.owned_units = {
        {1, 1, 1, true, {}, {}, {0}},
        {1, 2, 1, true, {}, {}, {7, 13}},
        {9, 1, 1, true, {}, {}, {20}},
    };
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert((carry->board_slots == std::vector<std::int32_t>{0, 7, 13}));
    const auto outside = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 9; });
    assert(outside != result.units.end());
    assert((outside->board_slots == std::vector<std::int32_t>{20}));

    auto normal_ctx = context(active);
    normal_ctx.owned_units = {{1, 1, 1, true, {}, {}, {0}}};
    const auto normal_result = UnitPriorityPlanner{}.resolve(active, normal_ctx);
    const auto normal_carry = std::find_if(normal_result.units.begin(), normal_result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(normal_carry != normal_result.units.end());
    assert(normal_carry->board_slots.empty());
}

void shared_and_bridge_units_survive_pivot() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    auto next = comp();
    next.composition_id = "comp-B";
    next.units = {{1, UnitRole::MainCarry, true, 100}, {4, UnitRole::Frontline, true, 90}};
    next.main_carry_id = 1;
    manager.publish(next);
    const auto active = *manager.current();
    auto ctx = context(active);
    CompositionTransitionPlan transition;
    transition.shared_unit_ids = {1};
    transition.bridge_unit_ids = {2};
    transition.sell_candidate_unit_ids = {3};
    ctx.transition = transition;
    ctx.owned_units = {{1, 1, 1, true, {}}, {2, 1, 2, true, {}}, {3, 1, 1, false, {}}, {9, 1, 1, false, {}}};
    ctx.evidence = {{2, 0.2, 0.3, 0.8, 0}, {3, 0.1, 0.1, 0.8, 0}};
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    bool bridge=false, sell=false, replace=false, shared=false, seek=false;
    for (const auto& unit : result.units) {
        bridge |= unit.champion_id == 2 && unit.intent == UnitIntent::Hold && unit.relation == UnitStrategicRelation::Bridge;
        sell |= unit.champion_id == 3 && unit.intent == UnitIntent::SellCandidate;
        replace |= unit.champion_id == 9 && unit.intent == UnitIntent::Replace;
        shared |= unit.champion_id == 1 && unit.intent == UnitIntent::Keep &&
            unit.relation == UnitStrategicRelation::SharedCore;
        seek |= unit.champion_id == 4 && unit.intent == UnitIntent::Seek;
    }
    assert(bridge && sell && replace && shared && seek);
}
void equipped_items_restrict_sale_and_low_evidence_holds() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{8, 1, 1, true, {"item-x"}}, {7, 1, 1, false, {}}};
    ctx.evidence = {{7, 0.0, 0.0, 0.05, 0}};
    CompositionTransitionPlan transition;
    transition.sell_candidate_unit_ids = {8, 7};
    ctx.transition = transition;
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    for (const auto& unit : result.units) {
        if (unit.champion_id == 8) assert(unit.intent == UnitIntent::Hold && unit.sale_restricted);
        if (unit.champion_id == 7) assert(unit.intent == UnitIntent::Hold);
    }
}

void pairs_and_star_progress_are_not_sell_candidates() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    CompositionTransitionPlan transition;
    transition.sell_candidate_unit_ids = {8, 9, 10};
    ctx.transition = transition;
    ctx.owned_units = {
        {8, 2, 1, false, {}},
        {9, 1, 2, false, {}},
        {10, 1, 1, false, {}}
    };
    ctx.evidence = {{8, 0.0, 0.0, 0.8, 0}, {9, 0.0, 0.0, 0.8, 0}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    for (const auto& unit : result.units) {
        if (unit.champion_id == 8 || unit.champion_id == 9) {
            assert(unit.intent == UnitIntent::Hold);
            assert(unit.sale_restricted);
        }
        if (unit.champion_id == 10) {
            assert(unit.intent == UnitIntent::Hold);
            assert(!unit.sale_restricted);
        }
    }
}

void validated_item_snapshot_protects_outside_target_unit() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.match_id = 99;
    ctx.player_id = 0;
    ctx.round = 12;
    ctx.sequence = 31;
    ctx.owned_units = {{8, 1, 1, false, {}}};
    CompositionTransitionPlan transition;
    transition.sell_candidate_unit_ids = {8};
    ctx.transition = transition;
    PlannerEvidenceSnapshot evidence;
    evidence.match_id = 99;
    evidence.player_id = 0;
    evidence.composition_id = active.candidate.composition_id;
    evidence.composition_version = active.version;
    evidence.round = 12;
    evidence.sequence = 31;
    evidence.items.metadata.source = "ItemEngine";
    evidence.items.metadata.source_round = 12;
    evidence.items.metadata.expected_round = 12;
    evidence.items.metadata.quality = EvidenceQuality::Valid;
    evidence.items.metadata.available = true;
    evidence.items.metadata.source_sequence = 31;
    evidence.items.metadata.uncertainty = 0.0;
    evidence.items.metadata.calibration_version = "fixture.v1";
    evidence.items.metadata.unavailable_reason.clear();
    evidence.items.units.push_back({8, {"equipped-item"}, {}, 0.0, 0.0, true, false});
    ctx.planner_evidence = &evidence;
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    bool protected_unit = false;
    for (const auto& unit : result.units)
        if (unit.champion_id == 8)
            protected_unit = unit.intent == UnitIntent::Hold && unit.sale_restricted;
    assert(protected_unit);
    assert(!result.evidence_rejected.empty()); // Board evidence was intentionally absent.

    auto mismatched_evidence = evidence;
    mismatched_evidence.items.metadata.source_sequence = 30;
    auto mismatched_context = ctx;
    mismatched_context.planner_evidence = &mismatched_evidence;
    const auto mismatched_result = UnitPriorityPlanner{}.resolve(active, mismatched_context);
    assert(std::find(mismatched_result.evidence_consumed.begin(),
        mismatched_result.evidence_consumed.end(), "ItemEngine:equipped_item_risk") ==
        mismatched_result.evidence_consumed.end());
}

void board_gap_increases_matching_missing_unit_priority() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.match_id = 91; ctx.player_id = 0; ctx.round = 10;
    ctx.owned_units = {{1, 1, 1, true, {}}};
    PlannerEvidenceSnapshot evidence;
    evidence.match_id = 91; evidence.player_id = 0;
    evidence.composition_id = active.candidate.composition_id;
    evidence.composition_version = active.version; evidence.round = 10;
    auto& metadata = evidence.board.metadata;
    metadata.source = "BoardEvaluation";
    metadata.source_round = 10; metadata.expected_round = 10;
    metadata.quality = EvidenceQuality::Valid; metadata.available = true;
    metadata.uncertainty = 0.0; metadata.calibration_version = "fixture.v1"; metadata.unavailable_reason.clear();
    evidence.board.missing_frontline_count = 1;
    ctx.planner_evidence = &evidence;
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto frontline = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 2; });
    assert(frontline != result.units.end());
    assert(frontline->intent == UnitIntent::Seek);
    assert(frontline->priority == 464);
    assert(std::find(result.evidence_consumed.begin(), result.evidence_consumed.end(),
        "BoardEvaluation:role_gap_priority_context") != result.evidence_consumed.end());
}

void composition_hierarchy_beats_easy_external_upgrade() {
    ActiveCompositionManager manager;
    auto candidate = comp();
    candidate.units = {
        {1, UnitRole::MainCarry, true, 100},
        {2, UnitRole::Frontline, true, 90},
        {3, UnitRole::Support, false, 60},
        {4, UnitRole::Flex, false, 40}
    };
    manager.publish(candidate);
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {
        {1, 2, 1, true, {}},
        {4, 1, 1, false, {}},
        {9, 2, 2, true, {}}
    };
    ctx.evidence = {
        {1, 0.2, 0.2, 0.9, 2, 1, -1, false},
        {4, 0.2, 0.2, 0.9, 0, 0, -1, false},
        {9, 1.0, 1.0, 1.0, 0, 0, -1, false}
    };
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 1; });
    const auto flex = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 4; });
    const auto external = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 9; });
    assert(carry != result.units.end() && carry->tier == UnitPriorityTier::Carry);
    assert(carry->intent == UnitIntent::Upgrade && carry->target_star == 2);
    assert(flex != result.units.end() && flex->tier == UnitPriorityTier::Composition);
    assert(external != result.units.end() && external->priority < flex->priority);
    assert(external->intent == UnitIntent::Hold); // Pair protected, but not promoted above target units.
}

void trait_completion_has_explicit_intermediate_tier() {
    ActiveCompositionManager manager;
    auto candidate = comp();
    candidate.units = {
        {1, UnitRole::Frontline, true, 90},
        {2, UnitRole::Support, false, 70},
        {3, UnitRole::Flex, false, 50}
    };
    manager.publish(candidate);
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{1, 1, 1, true, {}}, {2, 1, 1, false, {}}, {3, 1, 1, false, {}}};
    ctx.evidence = {
        {1, 0.7, 0.7, 0.9, 0, 0, -1, false},
        {2, 0.2, 0.9, 0.9, 0, 0, -1, true},
        {3, 0.2, 0.2, 0.9, 0, 0, -1, false}
    };
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto trait_piece = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 2; });
    const auto flex = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 3; });
    const auto core = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 1; });
    assert(trait_piece != result.units.end() && trait_piece->tier == UnitPriorityTier::TraitCompletion);
    assert(core != result.units.end() && core->tier == UnitPriorityTier::Core);
    assert(core->priority > trait_piece->priority);
    assert(flex != result.units.end() && trait_piece->priority > flex->priority);
    assert(std::find_if(trait_piece->reasons.begin(), trait_piece->reasons.end(),
        [](const auto& r) { return r.code == UnitReasonCode::TraitCompletionPriority; }) != trait_piece->reasons.end());
}

void shop_copies_advance_two_star_priority_for_core() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.gold_available = 1;
    ctx.owned_units = {{1, 1, 1, false, {}}};
    ctx.evidence = {{1, 0.0, 0.0, 0.9, 1, 1, 1, false}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent == UnitIntent::Upgrade);
    assert(carry->target_star == 2);
    assert(std::find_if(carry->reasons.begin(), carry->reasons.end(),
        [](const auto& r) { return r.code == UnitReasonCode::UpgradeProgress; }) != carry->reasons.end());
}


void unaffordable_shop_copy_does_not_create_upgrade_priority() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.gold_available = 2;
    ctx.owned_units = {{1, 1, 1, false, {}}};
    ctx.evidence = {{1, 0.0, 0.0, 0.9, 1, 1, 4, false}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent == UnitIntent::Keep);
    assert(carry->target_star == 0);
}

void shop_upgrade_progress_respects_affordable_offer_count() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.gold_available = 3;
    ctx.owned_units = {{1, 1, 1, false, {}}};
    ctx.evidence = {{1, 0.0, 0.0, 0.9, 0, 2, 3, false}};
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent == UnitIntent::Keep);

    ctx.gold_available = 6;
    result = UnitPriorityPlanner{}.resolve(active, ctx);
    carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent == UnitIntent::Upgrade);
    assert(carry->target_star == 2);
    assert(carry->copies_in_shop == 2);
    assert(carry->affordable_shop_copies == 2);
    assert(carry->copies_toward_next_star == 2);
    assert(carry->copies_needed_for_next_star == 0);
    assert(!carry->has_pair && carry->copies_needed_for_pair == 1);
}

void missing_targets_keep_shop_and_pool_facts_separate() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.gold_available = 3;
    UnitPriorityEvidence evidence;
    evidence.champion_id = 3;
    evidence.confidence = 0.9;
    evidence.copies_in_shop = 2;
    evidence.unit_cost = 3;
    evidence.pool_remaining = 4;
    ctx.evidence = {evidence};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto target = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 3; });
    assert(target != result.units.end());
    assert(target->target_unit && target->intent == UnitIntent::Seek);
    assert(target->copies_owned == 0 && target->copies_in_shop == 2);
    assert(target->affordable_shop_copies == 1);
    assert(target->pool_known && target->pool_remaining == 4);
    assert(target->copies_by_star[1] == 0 && target->copies_toward_next_star == 0);
    assert(!target->has_pair && target->copies_needed_for_pair == 2);
}

void external_temporary_unit_requires_explicit_reason() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{9, 1, 1, true, {}}};
    ctx.evidence = {{9, 0.9, 0.8, 0.95, 0, 0, -1, false}};
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    auto external = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 9; });
    assert(external != result.units.end() && external->intent == UnitIntent::Replace);

    ctx.temporary_support = {{9, "sustenta a frontline enquanto a peça core não aparece", 0.9}};
    result = UnitPriorityPlanner{}.resolve(active, ctx);
    external = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 9; });
    assert(external != result.units.end());
    assert(external->intent == UnitIntent::Hold);
    assert(external->tier == UnitPriorityTier::TemporarySupport);
    assert(std::find_if(external->reasons.begin(), external->reasons.end(),
        [](const auto& r) { return r.code == UnitReasonCode::TemporarySupportJustification; }) != external->reasons.end());
}

void priority_ties_are_deterministic_by_champion_id() {
    ActiveCompositionManager manager;
    auto candidate = comp();
    candidate.units = {
        {7, UnitRole::Flex, false, 50},
        {6, UnitRole::Flex, false, 50}
    };
    candidate.main_carry_id = 6; // Keep the fixture valid while both priorities remain tied.
    const auto publish = manager.publish(candidate);
    assert(publish.status == PublishStatus::Published);
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{7, 1, 1, false, {}}, {6, 1, 1, false, {}}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    assert(result.units.size() == 2);
    assert(result.units[0].priority == result.units[1].priority);
    assert(result.units[0].champion_id == 6);
    assert(result.units[1].champion_id == 7);
}

void copy_progress_preserves_mixed_star_tier_copies() {
    assert(copy_progress_toward_next_star(1, 1) == 0);
    assert(copy_progress_toward_next_star(2, 1) == 1);
    assert(copy_progress_toward_next_star(3, 1) == 2);
    // One 2-star plus two 1-star units represents five equivalent copies:
    // three are the 2-star baseline and two are progress toward 3-star.
    assert(copy_progress_toward_next_star(3, 2) == 0);
    assert(copy_progress_toward_next_star(5, 2) == 2);
    assert(copy_progress_toward_next_star(8, 2) == 5);
    assert(copy_progress_toward_next_star(9, 2) == 6);
    assert(copy_progress_toward_next_star(9, 3) == 0);
    assert(copy_progress_toward_next_star(0, 1) == 0);
}

void physical_star_tiers_prevent_false_mixed_upgrade_progress() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    UnitPriorityOwnedUnit mixed;
    mixed.champion_id = 1;
    mixed.copies = 5;
    mixed.highest_star = 2;
    mixed.on_board = true;
    mixed.copies_by_star[1] = 2;
    mixed.copies_by_star[2] = 1;
    ctx.owned_units = {mixed};
    // Deliberately misleading aggregate progress: physical tier counts win.
    ctx.evidence = {{1, 0.8, 0.7, 0.9, 6}};
    auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    auto found = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(found != result.units.end());
    assert(found->intent == UnitIntent::Keep);
    assert(found->target_star == 0);
    assert(found->copies_by_star[1] == 2 && found->copies_by_star[2] == 1);
    assert(found->copies_toward_next_star == 0);
    assert(found->copies_needed_for_next_star == 2);
    assert(!found->has_pair && found->copies_needed_for_pair == 1);

    mixed.copies = 9;
    mixed.copies_by_star[1] = 6;
    ctx.owned_units = {mixed};
    result = UnitPriorityPlanner{}.resolve(active, ctx);
    found = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(found != result.units.end());
    assert(found->intent == UnitIntent::Upgrade);
    assert(found->target_star == 3);
    assert(found->copies_by_star[1] == 6 && found->copies_by_star[2] == 1);
    assert(found->copies_toward_next_star == 2);
    assert(found->copies_needed_for_next_star == 0);
    assert(found->has_pair && found->copies_needed_for_pair == 0);
}

void unknown_shop_affordability_does_not_create_upgrade_priority() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    // A shop copy exists, but both cost and available gold are unknown.
    // The planner must not silently treat the offer as affordable.
    ctx.owned_units = {{1, 1, 1, false, {}}};
    ctx.evidence = {{1, 0.0, 0.0, 0.9, 1, 1, -1, false}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& u) { return u.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent == UnitIntent::Keep);
    assert(carry->target_star == 0);
}

void two_owned_one_star_copies_do_not_form_an_upgrade() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    // Two 1-star instances are only one additional copy beyond the base unit.
    ctx.owned_units = {{1, 2, 1, true, {}}};
    ctx.evidence = {{1, 0.8, 0.7, 0.9, 1}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->intent != UnitIntent::Upgrade);
    assert(carry->target_star == 0);
}

void unavailable_contribution_is_not_promoted_to_measured_evidence() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    ctx.owned_units = {{1, 1, 1, true, {}}};

    UnitPriorityEvidence evidence;
    evidence.champion_id = 1;
    evidence.board_contribution = 1.0;
    evidence.synergy_contribution = 1.0;
    evidence.confidence = 0.9;
    evidence.board_contribution_available = false;
    evidence.synergy_contribution_available = false;
    ctx.evidence = {evidence};

    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->board_contribution == 0.0);
    assert(carry->synergy_contribution == 0.0);
    assert(std::none_of(carry->reasons.begin(), carry->reasons.end(),
        [](const auto& reason) {
            return reason.code == UnitReasonCode::BoardContribution ||
                reason.code == UnitReasonCode::SynergyContribution;
        }));
}

void duplicate_physical_units_are_aggregated_by_champion_identity() {
    ActiveCompositionManager manager;
    manager.publish(comp());
    const auto active = *manager.current();
    auto ctx = context(active);
    UnitPriorityOwnedUnit board_copy;
    board_copy.champion_id = 1; board_copy.copies = 1; board_copy.highest_star = 1;
    board_copy.on_board = true; board_copy.copies_by_star[1] = 1;
    UnitPriorityOwnedUnit bench_copy;
    bench_copy.champion_id = 1; bench_copy.copies = 1; bench_copy.highest_star = 1;
    bench_copy.copies_by_star[1] = 1; bench_copy.equipped_item_ids = {"item-x"};
    UnitPriorityOwnedUnit second_bench_copy;
    second_bench_copy.champion_id = 1; second_bench_copy.copies = 1;
    second_bench_copy.highest_star = 1; second_bench_copy.copies_by_star[1] = 1;
    ctx.owned_units = {board_copy, bench_copy, second_bench_copy};
    ctx.evidence = {{1, 0.8, 0.7, 0.9, 0}};
    const auto result = UnitPriorityPlanner{}.resolve(active, ctx);
    const auto carry = std::find_if(result.units.begin(), result.units.end(),
        [](const auto& unit) { return unit.champion_id == 1; });
    assert(carry != result.units.end());
    assert(carry->copies_owned == 3);
    assert(carry->highest_star == 1);
    assert(carry->on_board);
    assert(carry->copies_by_star[1] == 3);
    assert(carry->has_pair);
    assert(carry->intent == UnitIntent::Upgrade);
    assert(carry->target_star == 2);
    assert(carry->sale_restricted);
    assert(std::find_if(carry->reasons.begin(), carry->reasons.end(),
        [](const auto& reason) { return reason.code == UnitReasonCode::EquippedItemRisk; })
        != carry->reasons.end());
}

void missing_active_is_safe() {
    auto result = UnitPriorityPlanner{}.resolve(std::nullopt, {});
    assert(!result.stale && result.units.empty());
    assert(result.stale_reason.empty());
}
}
int main() {
    std::cerr << "RUN resolves_keep_upgrade_seek_and_version\n";
    resolves_keep_upgrade_seek_and_version();
    std::cerr << "PASS resolves_keep_upgrade_seek_and_version\n";
    std::cerr << "RUN shared_and_bridge_units_survive_pivot\n";
    observed_board_slots_survive_unit_aggregation();
    shared_and_bridge_units_survive_pivot();
    std::cerr << "PASS shared_and_bridge_units_survive_pivot\n";
    std::cerr << "RUN equipped_items_restrict_sale_and_low_evidence_holds\n";
    equipped_items_restrict_sale_and_low_evidence_holds();
    std::cerr << "PASS equipped_items_restrict_sale_and_low_evidence_holds\n";
    std::cerr << "RUN pairs_and_star_progress_are_not_sell_candidates\n";
    pairs_and_star_progress_are_not_sell_candidates();
    std::cerr << "PASS pairs_and_star_progress_are_not_sell_candidates\n";
    std::cerr << "RUN validated_item_snapshot_protects_outside_target_unit\n";
    validated_item_snapshot_protects_outside_target_unit();
    std::cerr << "PASS validated_item_snapshot_protects_outside_target_unit\n";
    std::cerr << "RUN board_gap_increases_matching_missing_unit_priority\n";
    board_gap_increases_matching_missing_unit_priority();
    std::cerr << "PASS board_gap_increases_matching_missing_unit_priority\n";
    std::cerr << "RUN composition_hierarchy_beats_easy_external_upgrade\n";
    composition_hierarchy_beats_easy_external_upgrade();
    std::cerr << "PASS composition_hierarchy_beats_easy_external_upgrade\n";
    std::cerr << "RUN trait_completion_has_explicit_intermediate_tier\n";
    trait_completion_has_explicit_intermediate_tier();
    std::cerr << "PASS trait_completion_has_explicit_intermediate_tier\n";
    std::cerr << "RUN shop_copies_advance_two_star_priority_for_core\n";
    shop_copies_advance_two_star_priority_for_core();
    std::cerr << "PASS shop_copies_advance_two_star_priority_for_core\n";
    std::cerr << "RUN shop_upgrade_progress_respects_affordable_offer_count\n";
    shop_upgrade_progress_respects_affordable_offer_count();
    std::cerr << "PASS shop_upgrade_progress_respects_affordable_offer_count\n";
    std::cerr << "RUN unaffordable_shop_copy_does_not_create_upgrade_priority\n";
    unaffordable_shop_copy_does_not_create_upgrade_priority();
    std::cerr << "PASS unaffordable_shop_copy_does_not_create_upgrade_priority\n";
    std::cerr << "RUN missing_targets_keep_shop_and_pool_facts_separate\n";
    missing_targets_keep_shop_and_pool_facts_separate();
    std::cerr << "PASS missing_targets_keep_shop_and_pool_facts_separate\n";
    std::cerr << "RUN external_temporary_unit_requires_explicit_reason\n";
    external_temporary_unit_requires_explicit_reason();
    std::cerr << "PASS external_temporary_unit_requires_explicit_reason\n";
    std::cerr << "RUN priority_ties_are_deterministic_by_champion_id\n";
    priority_ties_are_deterministic_by_champion_id();
    std::cerr << "PASS priority_ties_are_deterministic_by_champion_id\n";
    std::cerr << "RUN copy_progress_preserves_mixed_star_tier_copies\\n";
    copy_progress_preserves_mixed_star_tier_copies();
    std::cerr << "PASS copy_progress_preserves_mixed_star_tier_copies\\n";
    std::cerr << "RUN physical_star_tiers_prevent_false_mixed_upgrade_progress\\n";
    physical_star_tiers_prevent_false_mixed_upgrade_progress();
    std::cerr << "PASS physical_star_tiers_prevent_false_mixed_upgrade_progress\\n";
    std::cerr << "RUN unknown_shop_affordability_does_not_create_upgrade_priority\\n";
    unknown_shop_affordability_does_not_create_upgrade_priority();
    std::cerr << "PASS unknown_shop_affordability_does_not_create_upgrade_priority\\n";
    std::cerr << "RUN two_owned_one_star_copies_do_not_form_an_upgrade\n";
    two_owned_one_star_copies_do_not_form_an_upgrade();
    std::cerr << "PASS two_owned_one_star_copies_do_not_form_an_upgrade\n";
    std::cerr << "RUN unavailable_contribution_is_not_promoted_to_measured_evidence\n";
    unavailable_contribution_is_not_promoted_to_measured_evidence();
    std::cerr << "PASS unavailable_contribution_is_not_promoted_to_measured_evidence\n";
    std::cerr << "RUN missing_active_is_safe\n";
    missing_active_is_safe();
    std::cerr << "PASS missing_active_is_safe\n";
    std::cerr << "RUN duplicate_physical_units_are_aggregated_by_champion_identity\\n";
    duplicate_physical_units_are_aggregated_by_champion_identity();
    std::cerr << "PASS duplicate_physical_units_are_aggregated_by_champion_identity\\n";
    std::cout << "Unit Priority Planner tests passed\n";
}
