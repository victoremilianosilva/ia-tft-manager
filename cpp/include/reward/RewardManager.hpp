#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <string>
#include <unordered_map>
#include <vector>

namespace tft {

struct RewardManagerState {
    double previous_board_power{0.0};
    double previous_positioning_score{0.0};
    double previous_synergy_score{0.0};
    int previous_level{1};
    int previous_gold{0};
    double last_combat_reward{0.0};
    double total_reward{0.0};
    double round_reward{0.0};
};

// Native reward calculations shared by the Engine. The effective PPO carrier
// is assembled by TFTEngine::step and then consumed by Trainer/RolloutBuffer.
struct EconomicRewardBreakdown {
    double interest{0.0};
    double xp{0.0};
    double shop_opportunity{0.0};
    double total{0.0};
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
    void reset() noexcept { state_ = RewardManagerState{}; }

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
    // Action types: 0=buy, 1=reroll, 2=buy XP, 5=sell.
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
            action_type == 2 || action_type == 5;
        if (!supported_action) return result;

        // A reroll with no actionable matching copy before or after is neutral:
        // it must not be penalized merely for spending the reroll cost.
        // XP spending is evaluated only when a full board has a native reserve
        // waiting to use the additional capacity.
        const bool interest_context =
            action_type == 0 || action_type == 5 ||
            (action_type == 1 &&
                (shop_opportunity_before > 0.0 || shop_opportunity_after > 0.0)) ||
            (action_type == 2 && capacity_pressure > 0.0);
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
            !std::isfinite(role_alignment) ||
            immediate_strength < 0.0 || immediate_strength > 1.0 ||
            composition_fit < 0.0 || composition_fit > 1.0 ||
            role_alignment < 0.0 || role_alignment > 1.0) {
            return result;
        }

        result.evidence_accepted = true;
        result.immediate_strength = immediate_strength;
        result.composition_fit = composition_fit;
        result.role_alignment = role_alignment;
        const double stage_factor = std::clamp(
            0.90 + 0.04 * static_cast<double>(stage - 1), 0.90, 1.20);
        const double assignment_quality =
            0.45 * immediate_strength +
            0.35 * composition_fit +
            0.20 * role_alignment;
        result.total = std::clamp(
            0.012 * std::tanh(2.0 * (assignment_quality - 0.45) * stage_factor),
            -0.012, 0.012);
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

    double calculate_combat_reward(bool won, double damage_dealt=0.0,
        double damage_taken=0.0, int enemy_alive=0, int own_alive=0) noexcept {
        double r = won ? 2.0 : -2.0;
        if (damage_dealt > 0) r += std::min(std::tanh(damage_dealt/10.0), 1.0);
        if (own_alive > 0) r += std::min(own_alive*0.05, 0.25);
        if (enemy_alive > 0) r -= std::min(enemy_alive*0.05, 0.25);
        if (damage_taken > 0) r -= std::min(std::tanh(damage_taken/15.0), 0.75);
        state_.last_combat_reward = r;
        return r;
    }
    double calculate_power_reward(double current) noexcept {
        const double delta=current-state_.previous_board_power;
        state_.previous_board_power=current;
        return std::abs(delta)<1e-6 ? 0.0 : std::tanh(delta/10.0);
    }
    double calculate_synergy_reward(double current) noexcept {
        const double delta=current-state_.previous_synergy_score;
        state_.previous_synergy_score=current;
        return std::tanh(delta);
    }
    double calculate_positioning_reward(double current) noexcept {
        const double delta=current-state_.previous_positioning_score;
        state_.previous_positioning_score=current;
        return std::tanh(delta)*0.5;
    }
    double calculate_level_reward(int level) noexcept {
        if (level <= state_.previous_level) return 0.0;
        const int delta=level-state_.previous_level;
        state_.previous_level=level;
        return std::min(delta*0.5,1.5);
    }
    double calculate_economy_reward(double gold, int /*level*/, double hp) const noexcept {
        double r=0.0;
        for(int threshold=10;threshold<=50;threshold+=10) if(gold>=threshold) r+=0.05;
        if(hp<=15) r-=0.15; else if(hp<=30) r-=0.05;
        return r;
    }
    double calculate_streak_reward(int win_streak,int loss_streak) const noexcept {
        double r=0;
        if(win_streak>=2) r+=std::min(win_streak*0.03,0.15);
        if(loss_streak>=2) r+=std::min(loss_streak*0.02,0.10);
        return r;
    }
    double calculate_board_reward(int occupied,int max_units) const noexcept {
        return max_units<=0 ? 0.0 : std::max(0,occupied)/static_cast<double>(max_units)*0.15;
    }
    double calculate_action_reward(const std::string& /*action_type*/,bool success,double action_value=0.0) const noexcept {
        return success ? action_value : -0.10;
    }
    double calculate_total_reward(double combat=0,double power=0,double synergy=0,
        double positioning=0,double level=0,double economy=0,double streak=0,
        double board=0,double action=0) noexcept {
        const double total=combat+power+synergy+positioning+level+economy+streak+board+action;
        state_.round_reward=std::clamp(total,-5.0,5.0);
        state_.total_reward+=state_.round_reward;
        return state_.round_reward;
    }
    RewardManagerState get_state() const noexcept { return state_; }
private:
    RewardManagerState state_{};
};

} // namespace tft
