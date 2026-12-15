#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <string>
#include <vector>

namespace tft {

// Native reward calculations shared by the Engine. The effective PPO carrier
// is assembled by TFTEngine::step and then consumed by Trainer/RolloutBuffer.
struct CombatRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    double outcome{0.0};
    double damage_dealt{0.0};
    double damage_taken{0.0};
    double own_survivors{0.0};
    double enemy_survivors{0.0};
    double total{0.0};
    bool evidence_accepted{false};
};

struct EconomicRewardBreakdown {
    double interest{0.0};
    double xp{0.0};
    double shop_opportunity{0.0};
    double total{0.0};
};

struct AcquisitionRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    double selected_copy_value{0.0};
    double composition_fit{0.0};
    double intent_fit{0.0};
    double board_contribution{0.0};
    double synergy_contribution{0.0};
    double effective_value{0.0};
    double total{0.0};
    bool evidence_accepted{false};
};

struct UnitProgressionRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    std::int32_t champion_id{-1};
    std::array<std::int32_t, 4> copies_before_by_star{};
    std::array<std::int32_t, 4> copies_after_by_star{};
    double progress_before{0.0};
    double progress_after{0.0};
    double progress_delta{0.0};
    bool pair_formed{false};
    bool pair_broken{false};
    bool upgrade_completed{false};
    bool upgraded_unit_removed{false};
    bool sale_restricted{false};
    bool bench_capacity_relieved{false};
    double sale_context_multiplier{1.0};
    double total{0.0};
    bool evidence_accepted{false};
};

struct OpportunityCostRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    double selected_value{0.0};
    double best_forgone_value{0.0};
    double margin{0.0};
    double total{0.0};
    bool evidence_accepted{false};
};

struct StrategicCoherenceRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    double continuity{0.0};
    double justified_pivot{0.0};
    double unproductive_pivot{0.0};
    double nonviable_persistence{0.0};
    double total{0.0};
    bool evidence_accepted{false};
};

struct ActionEfficiencyRewardBreakdown {
    static constexpr std::uint32_t kVersion = 1;
    std::uint32_t version{kVersion};
    std::uint32_t prior_repeats{0};
    double total{0.0};
    bool evidence_accepted{false};
};

class RewardManager {
public:
    // Resolved native PvP outcome. Each term is explicit for auditability;
    // invalid or unavailable evidence is neutral rather than fabricated.
    static CombatRewardBreakdown calculate_native_combat_reward(
        bool won, double damage_dealt, double damage_taken,
        std::int32_t enemy_alive, std::int32_t own_alive,
        bool evidence_available
    ) noexcept {
        CombatRewardBreakdown result{};
        if (!evidence_available || !std::isfinite(damage_dealt) ||
            !std::isfinite(damage_taken) || damage_dealt < 0.0 ||
            damage_taken < 0.0 || enemy_alive < 0 || own_alive < 0) {
            return result;
        }
        result.evidence_accepted = true;
        result.outcome = won ? 2.0 : -2.0;
        result.damage_dealt = damage_dealt > 0.0
            ? std::min(std::tanh(damage_dealt / 10.0), 1.0) : 0.0;
        result.own_survivors = own_alive > 0
            ? std::min(static_cast<double>(own_alive) * 0.05, 0.25) : 0.0;
        result.enemy_survivors = enemy_alive > 0
            ? -std::min(static_cast<double>(enemy_alive) * 0.05, 0.25) : 0.0;
        result.damage_taken = damage_taken > 0.0
            ? -std::min(std::tanh(damage_taken / 15.0), 0.75) : 0.0;
        result.total = result.outcome + result.damage_dealt +
            result.own_survivors + result.enemy_survivors + result.damage_taken;
        return result;
    }

    // Factual strategic coherence from the player's own native board state.
    // Trait signatures come from deployed units and catalog traits only.
    static StrategicCoherenceRewardBreakdown calculate_native_strategic_coherence_reward(
        const std::vector<std::string>& traits_before,
        const std::vector<std::string>& traits_after,
        bool evidence_available, bool board_changed,
        bool unproductive_pivot_confirmed,
        bool persistent_nonviable_confirmed
    ) noexcept {
        StrategicCoherenceRewardBreakdown result{};
        if (!evidence_available || !board_changed) return result;
        result.evidence_accepted = true;
        std::size_t gained = 0, lost = 0;
        for (const auto& trait : traits_after)
            if (std::find(traits_before.begin(), traits_before.end(), trait) == traits_before.end()) ++gained;
        for (const auto& trait : traits_before)
            if (std::find(traits_after.begin(), traits_after.end(), trait) == traits_after.end()) ++lost;
        if (persistent_nonviable_confirmed && traits_after.empty()) {
            result.nonviable_persistence = -0.004;
        } else if (unproductive_pivot_confirmed && traits_after.empty()) {
            result.unproductive_pivot = -0.006;
        } else if (gained == 0 && lost == 0 && !traits_after.empty()) {
            result.continuity = 0.002;
        } else if (gained > 0 && lost > 0 && traits_after.size() >= traits_before.size()) {
            result.justified_pivot = 0.006;
        }
        result.total = std::clamp(result.continuity + result.justified_pivot +
            result.unproductive_pivot + result.nonviable_persistence, -0.01, 0.01);
        return result;
    }

    // Penalize only a third-or-later exact repetition of a native no-effect
    // action. The caller must exclude PASS, blocked, partial, overridden and
    // not-processed decisions and provide an identity-stable signature window.
    // The small ramp is bounded and deliberately independent of action frequency.
    static ActionEfficiencyRewardBreakdown calculate_action_efficiency_reward(
        std::uint32_t prior_exact_no_effect_repeats,
        bool native_no_effect_evidence
    ) noexcept {
        ActionEfficiencyRewardBreakdown result{};
        result.prior_repeats = prior_exact_no_effect_repeats;
        if (!native_no_effect_evidence || prior_exact_no_effect_repeats < 2)
            return result;
        result.evidence_accepted = true;
        const auto severity = std::min<std::uint32_t>(
            prior_exact_no_effect_repeats - 1, 3);
        result.total = std::clamp(-0.002 * static_cast<double>(severity), -0.006, 0.0);
        return result;
    }

    // Contextual economic shaping. It values only observable changes in
    // realized interest thresholds, useful XP/level progress and actionable
    // shop opportunities. Raw gold balance or spending is never rewarded.
    // Action types: 0=buy, 1=reroll, 2=buy XP, 5=sell, 6=pass.
    static EconomicRewardBreakdown calculate_economic_reward(
        std::int32_t action_type,
        std::int32_t interest_before,
        std::int32_t interest_after,
        double xp_progress_before,
        double xp_progress_after,
        double shop_opportunity_before,
        double shop_opportunity_after,
        double capacity_pressure,
        double health_pressure,
        std::int32_t stage,
        bool evidence_available
    ) noexcept {
        EconomicRewardBreakdown result{};
        if (!evidence_available || stage < 1 ||
            interest_before < 0 || interest_after < 0 ||
            !std::isfinite(xp_progress_before) ||
            !std::isfinite(xp_progress_after) ||
            !std::isfinite(shop_opportunity_before) ||
            !std::isfinite(shop_opportunity_after) ||
            !std::isfinite(capacity_pressure) ||
            !std::isfinite(health_pressure) ||
            shop_opportunity_before < 0.0 || shop_opportunity_before > 1.0 ||
            shop_opportunity_after < 0.0 || shop_opportunity_after > 1.0 ||
            capacity_pressure < 0.0 || capacity_pressure > 1.0 ||
            health_pressure < 1.0 || health_pressure > 1.5) {
            return result;
        }

        const double stage_factor = std::clamp(
            0.90 + 0.04 * static_cast<double>(stage - 1), 0.90, 1.20);
        const bool supported_action =
            action_type == 0 || action_type == 1 ||
            action_type == 2 || action_type == 5 || action_type == 6;
        if (!supported_action) return result;

        // A reroll with no actionable matching copy before or after is neutral:
        // it must not be penalized merely for spending the reroll cost.
        // XP progress reward is evaluated only when a full board has a native
        // reserve waiting to use the additional capacity. Its realized interest
        // loss is independent: BUY_XP still competes with preserving gold even
        // when no reserve is currently waiting on the bench.
        const bool interest_context =
            action_type == 0 || action_type == 2 || action_type == 5 ||
            (action_type == 1 &&
                (shop_opportunity_before > 0.0 || shop_opportunity_after > 0.0));
        if (interest_context) {
            result.interest = std::clamp(
                0.01 * static_cast<double>(interest_after - interest_before),
                -0.025, 0.025);
        }

        if (action_type == 2 && capacity_pressure > 0.0) {
            result.xp = 0.015 * std::tanh(
                (xp_progress_after - xp_progress_before) *
                capacity_pressure * health_pressure * stage_factor);
        }
        if (action_type == 1 &&
            (shop_opportunity_before > 0.0 || shop_opportunity_after > 0.0)) {
            result.shop_opportunity = 0.02 * std::tanh(
                (shop_opportunity_after - shop_opportunity_before) *
                health_pressure * stage_factor);
        } else if (action_type == 6 && shop_opportunity_before > 0.0) {
            // PASS is neutral unless the exact pre-action shop contains an
            // affordable copy-progress opportunity that preserves the reserve
            // (or the caller has established emergency stabilization pressure).
            result.shop_opportunity = -0.01 * std::tanh(
                shop_opportunity_before * health_pressure * stage_factor);
        }

        result.total = std::clamp(
            result.interest + result.xp + result.shop_opportunity,
            -0.05, 0.05);
        return result;
    }

    struct ItemAssignmentRewardBreakdown {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        double immediate_strength{0.0};
        double composition_fit{0.0};
        double role_alignment{0.0};
        double total{0.0};
        bool evidence_accepted{false};
    };

    // Small, signed item-assignment shaping. It is emitted only for a
    // successfully applied inventory equip or craft-and-equip action.
    // Inputs are native ItemEngine/catalog facts; no planner/Evaluator score
    // is used. Crafting has no extra bonus: the resulting equipped item is
    // valued once, avoiding a duplicate reward for the same equipment.
    static ItemAssignmentRewardBreakdown calculate_item_assignment_reward(
        std::int32_t action_type,
        double immediate_strength,
        double composition_fit,
        double role_alignment,
        std::int32_t stage,
        bool evidence_available,
        bool action_succeeded
    ) noexcept {
        ItemAssignmentRewardBreakdown result{};
        if ((action_type != 7 && action_type != 8) ||
            !evidence_available || !action_succeeded || stage < 1 ||
            !std::isfinite(immediate_strength) ||
            !std::isfinite(composition_fit) ||
            !std::isfinite(role_alignment)) {
            return result;
        }

        result.evidence_accepted = true;
        result.immediate_strength = std::clamp(immediate_strength, 0.0, 1.0);
        result.composition_fit = std::clamp(composition_fit, 0.0, 1.0);
        result.role_alignment = std::clamp(role_alignment, 0.0, 1.0);
        const double stage_factor = std::clamp(
            0.90 + 0.04 * static_cast<double>(stage - 1), 0.90, 1.20);
        const double assignment_quality =
            0.45 * result.immediate_strength +
            0.35 * result.composition_fit +
            0.20 * result.role_alignment;
        result.total = std::clamp(
            0.012 * std::tanh(2.0 * (assignment_quality - 0.45) * stage_factor),
            -0.012, 0.012);
        return result;
    }

    // Realized copy progression. Acquisition values a legal offer before
    // execution; this component credits only pair/upgrade milestones and
    // protects demonstrably broken progress on SELL, avoiding a second generic
    // per-copy purchase bonus. A lone unpaired 1-star sale is neutral.
    static UnitProgressionRewardBreakdown calculate_native_unit_progression_reward(
        std::int32_t action_type,
        std::int32_t champion_id,
        const std::array<std::int32_t, 4>& copies_before_by_star,
        const std::array<std::int32_t, 4>& copies_after_by_star,
        double sale_context_multiplier,
        bool sale_restricted,
        bool bench_capacity_relieved,
        bool action_succeeded
    ) noexcept {
        UnitProgressionRewardBreakdown result{};
        result.champion_id = champion_id;
        result.copies_before_by_star = copies_before_by_star;
        result.copies_after_by_star = copies_after_by_star;
        result.sale_context_multiplier = sale_context_multiplier;
        result.sale_restricted = sale_restricted;
        result.bench_capacity_relieved = bench_capacity_relieved;
        if ((action_type != 0 && action_type != 5) || champion_id < 0 ||
            (bench_capacity_relieved && action_type != 5) ||
            !action_succeeded || !std::isfinite(sale_context_multiplier) ||
            sale_context_multiplier < 0.5 || sale_context_multiplier > 1.5) {
            return UnitProgressionRewardBreakdown{};
        }
        for (std::size_t star = 1; star <= 3; ++star) {
            if (copies_before_by_star[star] < 0 || copies_after_by_star[star] < 0 ||
                copies_before_by_star[star] > 99 || copies_after_by_star[star] > 99)
                return UnitProgressionRewardBreakdown{};
        }
        if (copies_before_by_star[0] != 0 || copies_after_by_star[0] != 0)
            return UnitProgressionRewardBreakdown{};

        const auto equivalent = [](const std::array<std::int32_t, 4>& counts) {
            return static_cast<double>(counts[1]) +
                3.0 * static_cast<double>(counts[2]) +
                9.0 * static_cast<double>(counts[3]);
        };
        result.evidence_accepted = true;
        result.progress_before = equivalent(copies_before_by_star) / 9.0;
        result.progress_after = equivalent(copies_after_by_star) / 9.0;
        result.progress_delta = result.progress_after - result.progress_before;
        const auto pair_formed_at = [&](std::size_t star) {
            return copies_before_by_star[star] % 3 == 1 &&
                copies_after_by_star[star] % 3 == 2;
        };
        const auto pair_broken_at = [&](std::size_t star) {
            return copies_before_by_star[star] % 3 == 2 &&
                copies_after_by_star[star] % 3 == 1;
        };
        result.pair_formed = pair_formed_at(1) || pair_formed_at(2);
        result.pair_broken = pair_broken_at(1) || pair_broken_at(2);
        result.upgrade_completed =
            copies_after_by_star[2] > copies_before_by_star[2] ||
            copies_after_by_star[3] > copies_before_by_star[3];
        result.upgraded_unit_removed =
            copies_after_by_star[2] < copies_before_by_star[2] ||
            copies_after_by_star[3] < copies_before_by_star[3];

        if (action_type == 0) {
            // Acquisition owns the positive BUY value. This contract records
            // partial/pair/upgrade facts for attribution but deliberately adds
            // no second reward for the same purchased copy or merge.
            result.total = 0.0;
        } else if (action_type == 5) {
            double severity = 0.0;
            if (result.pair_broken) severity += 1.0;
            if (copies_after_by_star[2] < copies_before_by_star[2]) severity += 1.5;
            if (copies_after_by_star[3] < copies_before_by_star[3]) severity += 2.0;
            if (severity > 0.0) {
                const double restriction_factor = sale_restricted ? 1.5 : 1.0;
                result.total = -0.002 * severity *
                    sale_context_multiplier * restriction_factor;
            }
            // Freeing a genuinely full bench is an observable capacity benefit;
            // ordinary sales are not rewarded merely for increasing gold.
            if (bench_capacity_relieved) result.total += 0.001;
        }
        result.total = std::clamp(result.total, -0.01, 0.004);
        return result;
    }

    // Acquisition may be rewarded only when the selected BUY produced a
    // measurable native copy-progress transition. A completed star upgrade
    // can preserve equivalent base-copy count, so it is accepted explicitly.
    static bool has_observed_acquisition_progress(
        const UnitProgressionRewardBreakdown& progression
    ) noexcept {
        return progression.evidence_accepted && progression.champion_id >= 0 &&
            (progression.progress_delta > 1e-9 || progression.upgrade_completed);
    }

    // Absolute acquisition value; fresh strategic evidence shapes the reward
    // but never gates PPO's ability to discover a useful purchase.
    static AcquisitionRewardBreakdown calculate_native_acquisition_reward(
        std::int32_t action_type, double selected_copy_value,
        double composition_fit, double intent_fit,
        double board_contribution, double synergy_contribution,
        bool strategic_evidence_available, bool selected_candidate_available,
        bool evidence_available, bool action_succeeded
    ) noexcept {
        AcquisitionRewardBreakdown result{};
        const double values[] = {selected_copy_value, composition_fit, intent_fit,
            board_contribution, synergy_contribution};
        for (double value : values) {
            if (!std::isfinite(value)) return result;
        }
        if (action_type != 0 || !action_succeeded || !evidence_available ||
            !selected_candidate_available || selected_copy_value <= 0.0 ||
            selected_copy_value > 1.0 || composition_fit < 0.0 || composition_fit > 1.0 ||
            intent_fit < 0.0 || intent_fit > 1.0 ||
            board_contribution < 0.0 || board_contribution > 1.0 ||
            synergy_contribution < 0.0 || synergy_contribution > 1.0 ||
            (!strategic_evidence_available &&
                (composition_fit != 0.0 || intent_fit != 0.0 ||
                 board_contribution != 0.0 || synergy_contribution != 0.0))) {
            return result;
        }
        result.evidence_accepted = true;
        result.selected_copy_value = selected_copy_value;
        result.composition_fit = composition_fit;
        result.intent_fit = intent_fit;
        result.board_contribution = board_contribution;
        result.synergy_contribution = synergy_contribution;
        const double contextual_fit = std::clamp(
            std::max(composition_fit, 0.20 * intent_fit +
                0.20 * board_contribution + 0.20 * synergy_contribution),
            0.0, 1.0);
        result.effective_value = selected_copy_value * (0.35 + 0.65 * contextual_fit);
        result.total = std::clamp(
            0.01 * std::tanh(2.0 * result.effective_value), 0.0, 0.01);
        return result;
    }

    // Relative value of the selected legal BUY versus the best other legal
    // shop BUY from the same native decision snapshot. Direct gold/interest
    // remains owned by the economic reward; realized board changes remain
    // owned by board quality. No Evaluator or planner score is consulted.
    static OpportunityCostRewardBreakdown calculate_native_opportunity_cost_reward(
        std::int32_t action_type,
        double selected_value,
        double best_forgone_value,
        std::int32_t alternatives_considered,
        bool selected_candidate_available,
        bool evidence_available,
        bool action_succeeded
    ) noexcept {
        OpportunityCostRewardBreakdown result{};
        if (action_type != 0 || !action_succeeded || !evidence_available ||
            !selected_candidate_available || alternatives_considered < 1 ||
            !std::isfinite(selected_value) || !std::isfinite(best_forgone_value) ||
            selected_value < 0.0 || selected_value > 1.0 ||
            best_forgone_value < 0.0 || best_forgone_value > 1.0 ||
            (selected_value <= 0.0 && best_forgone_value <= 0.0)) {
            return result;
        }
        result.evidence_accepted = true;
        result.selected_value = selected_value;
        result.best_forgone_value = best_forgone_value;
        result.margin = selected_value - best_forgone_value;
        // The component is deliberately small relative to the existing board
        // and economy terms. Its scale can be calibrated from native reward
        // distributions without requiring a trained PPO checkpoint.
        result.total = std::clamp(0.01 * std::tanh(2.0 * result.margin), -0.01, 0.01);
        return result;
    }

    // Native board-quality potential used by the existing reward manager.
    // Inputs are factual board evaluation components, never Evaluator output.
    static double calculate_board_quality_score(
        double positional_score, double structural_score, double active_synergy
    ) noexcept {
        if (!std::isfinite(positional_score) ||
            !std::isfinite(structural_score) ||
            !std::isfinite(active_synergy)) return 0.0;
        return std::clamp(
            0.40 * std::tanh(positional_score) +
            0.40 * std::tanh(structural_score) +
            0.20 * std::tanh(active_synergy),
            -1.0, 1.0);
    }

    // Bounded native board-quality delta routed as the effective PPO action reward.
    // Callers must provide causally matched before/after board evidence.
    static double calculate_board_quality_shadow_reward(
        double score_before, double score_after,
        std::int32_t action_cost, std::int32_t stage
    ) noexcept {
        if (!std::isfinite(score_before) || !std::isfinite(score_after) ||
            action_cost < 0 || stage < 1) return 0.0;
        const double delta = score_after - score_before;
        const double stage_factor = std::clamp(
            0.90 + 0.04 * static_cast<double>(stage - 1), 0.90, 1.20);
        const double cost_factor = 1.0 / (
            1.0 + static_cast<double>(action_cost) / 20.0);
        return std::clamp(
            0.10 * std::tanh(delta * stage_factor) * cost_factor,
            -0.10, 0.10);
    }

};

} // namespace tft
