#pragma once

#include "composition_intelligence/ActiveCompositionManager.hpp"
#include "composition_intelligence/contracts/CompositionContracts.hpp"

#include <algorithm>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <optional>
#include <string>

namespace tft::composition_intelligence {

// Facts are optional by design: an unavailable source must never be replaced
// with a guessed zero or a fabricated game-state value.
struct CompositionTargetLevelEvidence {
    std::optional<std::uint32_t> round;
    std::optional<std::uint32_t> stage;
    std::optional<std::int32_t> current_level;
    std::optional<std::int32_t> gold;
    std::optional<double> hp;
    std::optional<double> board_strength;
    std::optional<std::int32_t> main_carry_cost;
    std::optional<bool> main_carry_available;
    std::optional<std::uint32_t> available_target_units;
    std::optional<std::uint32_t> target_unit_count;
    std::optional<std::int32_t> target_unit_cost_total;
};

struct CompositionTargetLevelPlan {
    bool valid{false};
    bool evidence_current{false};
    std::int32_t target_level{0};
    std::uint64_t version{0};
    std::string composition_id;
    std::uint64_t composition_version{0};
    std::uint32_t selected_round{0};
    std::uint32_t evaluated_round{0};
    std::int32_t previous_target_level{0};
    std::string reason{"target_level_not_selected"};
    std::string revision_reason;
    std::string provenance{"native.composition-target-level.v1"};
    CompositionTargetLevelEvidence evidence;
};

struct CompositionTargetLevelUpdate {
    CompositionTargetLevelPlan plan;
    bool changed{false};
    bool revised{false};
    bool invalidated{false};
};

class CompositionTargetLevelPlanner {
public:
    static CompositionTargetLevelUpdate update(
        const CompositionTargetLevelPlan& previous,
        const std::optional<ActiveComposition>& active,
        const CompositionTargetLevelEvidence& evidence
    ) {
        CompositionTargetLevelUpdate result;
        result.plan = previous;

        if (!active || active->version == 0 ||
            ActiveCompositionManager::validate(active->candidate).size() != 0) {
            const std::string invalidation_reason = "active_composition_missing_or_invalidated";
            if (previous.valid ||
                (!previous.composition_id.empty() && previous.reason != invalidation_reason)) {
                result.plan.valid = false;
                result.plan.evidence_current = false;
                result.plan.target_level = 0;
                if (previous.valid)
                    result.plan.previous_target_level = previous.target_level;
                result.plan.version = previous.version + 1;
                result.plan.evaluated_round = evidence.round.value_or(previous.evaluated_round);
                result.plan.reason = invalidation_reason;
                result.plan.revision_reason = result.plan.reason;
                result.plan.evidence = evidence;
                result.changed = true;
                result.invalidated = previous.valid;
            } else if (!previous.composition_id.empty()) {
                result.plan.evaluated_round = evidence.round.value_or(previous.evaluated_round);
                result.plan.evidence = evidence;
            }
            return result;
        }

        const auto& candidate = active->candidate;
        const bool same_composition =
            previous.composition_id == candidate.composition_id &&
            previous.composition_version == active->version;

        if (evidence.main_carry_available && !*evidence.main_carry_available) {
            const std::string infeasible_reason =
                "main_carry_unavailable_composition_plan_infeasible";
            if (same_composition && !previous.valid && previous.reason == infeasible_reason) {
                result.plan.evaluated_round = evidence.round.value_or(previous.evaluated_round);
                result.plan.evidence = evidence;
                return result;
            }
            result.plan = previous;
            result.plan.valid = false;
            result.plan.evidence_current = false;
            result.plan.target_level = 0;
            if (previous.valid)
                result.plan.previous_target_level = previous.target_level;
            result.plan.version = previous.version + 1;
            result.plan.composition_id = candidate.composition_id;
            result.plan.composition_version = active->version;
            result.plan.evaluated_round = evidence.round.value_or(previous.evaluated_round);
            result.plan.reason = infeasible_reason;
            result.plan.revision_reason = result.plan.reason;
            result.plan.evidence = evidence;
            result.changed = true;
            result.invalidated = previous.valid;
            return result;
        }

        const auto missing_reason = missing_evidence_reason(evidence);
        if (!missing_reason.empty()) {
            if (same_composition && previous.valid) {
                result.plan.evidence_current = false;
                result.plan.evaluated_round = evidence.round.value_or(previous.evaluated_round);
                result.plan.reason = missing_reason;
                result.plan.evidence = evidence;
            } else {
                result.plan = {};
                const bool plan_identity_changed = !same_composition ||
                    previous.reason != missing_reason;
                result.plan.version = previous.version +
                    (plan_identity_changed ? 1u : 0u);
                result.plan.composition_id = candidate.composition_id;
                result.plan.composition_version = active->version;
                result.plan.evaluated_round = evidence.round.value_or(0);
                result.plan.reason = missing_reason;
                result.plan.provenance = "native.composition-target-level.v1";
                result.plan.evidence = evidence;
                result.changed = plan_identity_changed;
            }
            return result;
        }

        const auto required_level = static_cast<std::int32_t>(
            std::max(candidate.target_board_size, candidate.units.size()));
        const auto carry_cost = *evidence.main_carry_cost;
        std::int32_t desired = std::max(required_level,
            carry_cost >= 5 ? 9 : (carry_cost == 4 ? 8 : 7));
        desired = std::max(desired, *evidence.current_level);
        desired = std::clamp(desired, 1, 10);

        const bool expensive_composition = *evidence.target_unit_cost_total >= 28;
        const double required_hp_for_level_nine = expensive_composition ? 60.0 : 55.0;
        const std::int32_t required_gold_for_level_nine = expensive_composition ? 50 : 40;
        const bool target_availability_supports_level_nine =
            *evidence.available_target_units * 2 >= *evidence.target_unit_count;
        const bool healthy_horizon =
            *evidence.stage <= 4 && *evidence.round <= 28 &&
            *evidence.hp >= required_hp_for_level_nine &&
            *evidence.gold >= required_gold_for_level_nine &&
            *evidence.board_strength >= 0.20 &&
            target_availability_supports_level_nine;
        const bool severe_pressure =
            *evidence.stage >= 6 || *evidence.hp < 35.0 ||
            *evidence.gold < 15 || *evidence.board_strength < -0.10;

        if (carry_cost >= 5 && desired > required_level) {
            if (same_composition && previous.valid && previous.target_level == 9) {
                // Hysteresis: do not abandon a level-9 plan for a small dip.
                if (severe_pressure) desired = std::max(required_level, 8);
                else desired = 9;
            } else if (!healthy_horizon) {
                desired = std::max(required_level, 8);
            }
        } else if (carry_cost == 4 && desired > required_level && severe_pressure) {
            desired = std::max(required_level, 7);
        }
        // A plan cannot target a level the player has already surpassed.
        desired = std::max(desired, *evidence.current_level);
        desired = std::clamp(desired, 1, 10);

        const bool target_changed = !same_composition ||
            !previous.valid || previous.target_level != desired;
        if (!target_changed) {
            result.plan = previous;
            result.plan.evidence_current = true;
            result.plan.evaluated_round = *evidence.round;
            result.plan.evidence = evidence;
            result.plan.reason = "target_level_retained_with_current_evidence";
            return result;
        }

        result.plan = {};
        result.plan.valid = true;
        result.plan.evidence_current = true;
        result.plan.target_level = desired;
        result.plan.version = previous.version + 1;
        result.plan.composition_id = candidate.composition_id;
        result.plan.composition_version = active->version;
        result.plan.selected_round =
            same_composition && previous.valid && previous.selected_round > 0
                ? previous.selected_round : *evidence.round;
        result.plan.evaluated_round = *evidence.round;
        result.plan.previous_target_level = same_composition ? previous.target_level : 0;
        result.plan.evidence = evidence;
        result.plan.provenance = "native.composition-target-level.v1";

        if (!same_composition || !previous.valid) {
            result.plan.reason = carry_cost >= 5
                ? (desired >= 9 ? "five_cost_carry_level_9_with_healthy_horizon"
                                : "five_cost_carry_level_8_under_resource_or_horizon_pressure")
                : (carry_cost == 4 ? "four_cost_carry_level_8_target"
                                   : "lower_cost_carry_composition_requirement");
        } else {
            result.plan.reason = desired > previous.target_level
                ? "target_level_raised_after_material_evidence_improvement"
                : "target_level_reduced_after_material_feasibility_pressure";
            result.plan.revision_reason = result.plan.reason;
            result.revised = true;
        }
        result.changed = true;
        return result;
    }

private:
    static std::string missing_evidence_reason(
        const CompositionTargetLevelEvidence& evidence
    ) {
        if (!evidence.round || *evidence.round == 0) return "missing_round_evidence";
        if (!evidence.stage || *evidence.stage < 1 || *evidence.stage > 7)
            return "missing_or_invalid_stage_evidence";
        if (!evidence.current_level || *evidence.current_level < 1 || *evidence.current_level > 10)
            return "missing_or_invalid_current_level_evidence";
        if (!evidence.gold || *evidence.gold < 0) return "missing_or_invalid_gold_evidence";
        if (!evidence.hp || !std::isfinite(*evidence.hp) || *evidence.hp < 0.0 || *evidence.hp > 100.0)
            return "missing_or_invalid_hp_evidence";
        if (!evidence.board_strength || !std::isfinite(*evidence.board_strength))
            return "missing_or_invalid_board_strength_evidence";
        if (!evidence.main_carry_cost || *evidence.main_carry_cost < 1 || *evidence.main_carry_cost > 5)
            return "missing_or_invalid_main_carry_cost_evidence";
        if (!evidence.main_carry_available)
            return "main_carry_availability_evidence_missing";
        if (!evidence.available_target_units || !evidence.target_unit_count ||
            *evidence.target_unit_count == 0 ||
            *evidence.available_target_units > *evidence.target_unit_count)
            return "missing_or_invalid_target_unit_availability_evidence";
        if (!evidence.target_unit_cost_total || *evidence.target_unit_cost_total <= 0)
            return "missing_or_invalid_target_unit_cost_evidence";
        return {};
    }
};

} // namespace tft::composition_intelligence
