#include "composition_intelligence/CompositionTargetLevelPlanner.hpp"
#include "composition_intelligence/CompositionIntelligenceRuntime.hpp"
#include "strategy/EconomicController.hpp"

#include <cassert>
#include <cstddef>
#include <cstdint>
#include <optional>
#include <string>
#include <utility>

using namespace tft::composition_intelligence;

namespace {

ActiveComposition composition(
    std::string id,
    std::uint64_t version,
    std::int32_t carry_cost,
    std::size_t target_board_size = 8
) {
    CompositionCandidate candidate;
    candidate.composition_id = std::move(id);
    candidate.set_id = "18";
    candidate.patch = "test";
    candidate.units = {
        {1, UnitRole::MainCarry, true, 100},
        {2, UnitRole::Frontline, true, 90}
    };
    candidate.main_carry_id = 1;
    candidate.target_board_size = target_board_size;
    candidate.source_score = 0.8;
    (void)carry_cost; // Cost is a same-snapshot catalog fact, not candidate metadata.
    return {candidate, version};
}

CompositionTargetLevelEvidence healthy_evidence(std::int32_t carry_cost = 5) {
    CompositionTargetLevelEvidence evidence;
    evidence.round = 12;
    evidence.stage = 3;
    evidence.current_level = 6;
    evidence.gold = 52;
    evidence.hp = 82.0;
    evidence.board_strength = 0.45;
    evidence.main_carry_cost = carry_cost;
    evidence.main_carry_available = true;
    evidence.available_target_units = 2;
    evidence.target_unit_count = 2;
    evidence.target_unit_cost_total = 28;
    return evidence;
}

} // namespace

int main() {
    const auto active = composition("comp-a", 1, 5);
    const auto initial = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, healthy_evidence());
    assert(initial.changed);
    assert(!initial.revised);
    assert(initial.plan.valid);
    assert(initial.plan.evidence_current);
    assert(initial.plan.target_level == 9);
    assert(initial.plan.version == 1);
    assert(initial.plan.composition_id == "comp-a");
    assert(initial.plan.composition_version == 1);
    assert(initial.plan.selected_round == 12);
    assert(initial.plan.reason == "five_cost_carry_level_9_with_healthy_horizon");

    auto later_healthy = healthy_evidence();
    later_healthy.round = 14;
    const auto retained = CompositionTargetLevelPlanner::update(
        initial.plan, active, later_healthy);
    assert(!retained.changed);
    assert(!retained.revised);
    assert(retained.plan.target_level == 9);
    assert(retained.plan.version == initial.plan.version);
    assert(retained.plan.evidence_current);
    assert(retained.plan.evidence.round == 14);
    assert(retained.plan.evidence.stage == 3);

    // A stage transition must rebind the retained target to the exact next
    // decision boundary; old-stage evidence is never accepted as current.
    auto next_stage_evidence = healthy_evidence();
    next_stage_evidence.round = 22;
    next_stage_evidence.stage = 4;
    const auto next_stage = CompositionTargetLevelPlanner::update(
        retained.plan, active, next_stage_evidence);
    assert(!next_stage.changed);
    assert(next_stage.plan.valid);
    assert(next_stage.plan.evidence_current);
    assert(next_stage.plan.target_level == retained.plan.target_level);
    assert(next_stage.plan.evidence.round == 22);
    assert(next_stage.plan.evidence.stage == 4);

    auto missing_stage_evidence = next_stage_evidence;
    missing_stage_evidence.stage.reset();
    const auto stale_stage = CompositionTargetLevelPlanner::update(
        next_stage.plan, active, missing_stage_evidence);
    assert(stale_stage.plan.valid);
    assert(!stale_stage.plan.evidence_current);
    assert(stale_stage.plan.target_level == next_stage.plan.target_level);
    assert(stale_stage.plan.reason == "missing_or_invalid_stage_evidence");

    // Change the actual shadow economic posture while holding composition
    // evidence fixed. Target-level planning must remain unchanged.
    tft::strategy::StrategicSharedContext progression_context;
    progression_context.alive = true;
    progression_context.hp = 100.0;
    progression_context.gold = 50;
    progression_context.level = 4;
    progression_context.stage = 6;
    progression_context.xp_to_next = 4;
    progression_context.relative_board_power = 0.6;
    progression_context.progression_plan = tft::strategy::ProgressionPlan::LevelToEight;
    progression_context.evidence.progression_plan = true;
    progression_context.evidence.hp = true;
    progression_context.evidence.gold = true;
    progression_context.evidence.level = true;
    progression_context.evidence.stage = true;
    progression_context.evidence.xp_to_next = true;
    progression_context.evidence.relative_board_power = true;
    const auto progression_posture =
        tft::strategy::EconomicController{}.evaluate(progression_context);
    assert(progression_posture.posture == tft::strategy::EconomicPosture::InvestExperience);

    auto survival_context = progression_context;
    survival_context.hp = 20.0;
    survival_context.gold = 5;
    survival_context.level = 2;
    survival_context.stage = 1;
    survival_context.xp_to_next = 2;
    survival_context.relative_board_power = 0.1;
    const auto survival_posture =
        tft::strategy::EconomicController{}.evaluate(survival_context);
    assert(survival_posture.posture == tft::strategy::EconomicPosture::EmergencyInvestment);

    const auto after_economic_strategy_change =
        CompositionTargetLevelPlanner::update(retained.plan, active, later_healthy);
    assert(!after_economic_strategy_change.changed);
    assert(after_economic_strategy_change.plan.target_level == retained.plan.target_level);
    assert(after_economic_strategy_change.plan.version == retained.plan.version);

    auto pressure = healthy_evidence();
    pressure.round = 35;
    pressure.stage = 6;
    pressure.hp = 28.0;
    pressure.gold = 8;
    pressure.board_strength = -0.2;
    const auto revised = CompositionTargetLevelPlanner::update(
        retained.plan, active, pressure);
    assert(revised.changed);
    assert(revised.revised);
    assert(revised.plan.valid);
    assert(revised.plan.target_level == 8);
    assert(revised.plan.version == retained.plan.version + 1);
    assert(revised.plan.previous_target_level == 9);
    assert(revised.plan.selected_round == initial.plan.selected_round);
    assert(revised.plan.revision_reason ==
        "target_level_reduced_after_material_feasibility_pressure");

    auto missing = healthy_evidence();
    missing.main_carry_cost.reset();
    const auto unavailable = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, missing);
    assert(!unavailable.plan.valid);
    assert(!unavailable.plan.evidence_current);
    assert(unavailable.plan.target_level == 0);
    assert(unavailable.plan.version == 1);
    assert(unavailable.changed);
    assert(unavailable.plan.reason == "missing_or_invalid_main_carry_cost_evidence");

    const auto stale = CompositionTargetLevelPlanner::update(
        retained.plan, active, missing);
    assert(stale.plan.valid);
    assert(!stale.plan.evidence_current);
    assert(stale.plan.target_level == 9);
    assert(stale.plan.reason == "missing_or_invalid_main_carry_cost_evidence");

    const auto invalidated = CompositionTargetLevelPlanner::update(
        retained.plan, std::nullopt, healthy_evidence());
    assert(invalidated.changed);
    assert(invalidated.invalidated);
    assert(!invalidated.plan.valid);
    assert(invalidated.plan.target_level == 0);
    assert(invalidated.plan.previous_target_level == 9);
    assert(!invalidated.plan.revision_reason.empty());
    assert(invalidated.plan.version == retained.plan.version + 1);
    auto reactivated_evidence = healthy_evidence();
    reactivated_evidence.round = 16;
    const auto reactivated = CompositionTargetLevelPlanner::update(
        invalidated.plan, active, reactivated_evidence);
    assert(reactivated.plan.valid);
    assert(reactivated.plan.target_level == 9);
    assert(reactivated.plan.selected_round == 16);
    assert(reactivated.plan.version == invalidated.plan.version + 1);

    const auto switched = CompositionTargetLevelPlanner::update(
        revised.plan, composition("comp-b", 2, 4, 7), healthy_evidence(4));
    assert(switched.changed);
    assert(!switched.revised);
    assert(switched.plan.valid);
    assert(switched.plan.target_level == 8);
    assert(switched.plan.composition_id == "comp-b");
    assert(switched.plan.composition_version == 2);
    assert(switched.plan.selected_round == 12);
    assert(switched.plan.version == revised.plan.version + 1);

    auto unavailable_carry = healthy_evidence();
    unavailable_carry.main_carry_available = false;
    const auto no_carry = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, unavailable_carry);
    assert(!no_carry.plan.valid);
    assert(no_carry.plan.reason == "main_carry_unavailable_composition_plan_infeasible");
    const auto repeated_no_carry = CompositionTargetLevelPlanner::update(
        no_carry.plan, active, unavailable_carry);
    assert(!repeated_no_carry.changed);
    assert(repeated_no_carry.plan.version == no_carry.plan.version);
    const auto infeasible = CompositionTargetLevelPlanner::update(
        retained.plan, active, unavailable_carry);
    assert(infeasible.changed);
    assert(infeasible.invalidated);
    assert(!infeasible.plan.valid);
    assert(infeasible.plan.target_level == 0);
    assert(infeasible.plan.previous_target_level == 9);
    assert(!infeasible.plan.revision_reason.empty());
    assert(infeasible.plan.reason == "main_carry_unavailable_composition_plan_infeasible");

    auto expensive_but_underfunded = healthy_evidence();
    expensive_but_underfunded.gold = 42;
    expensive_but_underfunded.hp = 58.0;
    const auto cost_sensitive = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, expensive_but_underfunded);
    assert(cost_sensitive.plan.valid);
    assert(cost_sensitive.plan.target_level == 8);

    auto already_level_nine_under_pressure = pressure;
    already_level_nine_under_pressure.current_level = 9;
    const auto cannot_target_below_current = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, already_level_nine_under_pressure);
    assert(cannot_target_below_current.plan.valid);
    assert(cannot_target_below_current.plan.target_level == 9);

    auto unavailable_targets = healthy_evidence();
    unavailable_targets.available_target_units = 0;
    const auto availability_sensitive = CompositionTargetLevelPlanner::update(
        CompositionTargetLevelPlan{}, active, unavailable_targets);
    assert(availability_sensitive.plan.valid);
    assert(availability_sensitive.plan.target_level == 8);

    CompositionIntelligencePlayerRuntime runtime;
    assert(runtime.active.restore(active));
    runtime.target_level_plan = initial.plan;
    assert(runtime.composition_candidate_set.is_null());
    const auto runtime_snapshot = runtime.capture_snapshot();
    assert(runtime_snapshot.composition_candidate_set.is_null());
    assert(runtime_snapshot.version ==
        CompositionIntelligencePlayerRuntime::Snapshot::kVersion);
    runtime.reset();
    assert(runtime.restore_snapshot(runtime_snapshot));
    assert(runtime.active.current().has_value());
    assert(runtime.target_level_plan.valid);
    assert(runtime.target_level_plan.target_level == 9);
    assert(runtime.target_level_plan.version == initial.plan.version);

    return 0;
}
