#pragma once

#include <algorithm>
#include <cmath>
#include <cstdint>

namespace tft::reward_model {

inline double combat(
    bool won, double damage_dealt = 0.0, double damage_taken = 0.0,
    int enemy_alive = 0, int own_alive = 0
) noexcept {
    double reward = won ? 2.0 : -2.0;
    if (damage_dealt > 0.0)
        reward += std::min(std::tanh(damage_dealt / 10.0), 1.0);
    if (own_alive > 0)
        reward += std::min(static_cast<double>(own_alive) * 0.05, 0.25);
    if (enemy_alive > 0)
        reward -= std::min(static_cast<double>(enemy_alive) * 0.05, 0.25);
    if (damage_taken > 0.0)
        reward -= std::min(std::tanh(damage_taken / 15.0), 0.75);
    return reward;
}

// Single source of truth for the terminal placement reward.
inline double placement(int placement, int total_players) noexcept {
    if (total_players <= 1) return 0.0;
    return 1.0 - 2.0 *
        (static_cast<double>(placement - 1) /
         static_cast<double>(total_players - 1));
}

// Numeric strength of item effects explicitly modeled by CombatEngine.
inline double item_immediate_strength(
    double attack_damage, double attack_speed, double max_health, double armor,
    double critical_strike_chance, double critical_strike_damage,
    double omnivamp, double damage_amplification, double damage_reduction,
    double ability_power = 0.0, double magic_resist = 0.0, double mana = 0.0
) noexcept {
    const double raw =
        std::max(0.0, attack_damage) / 100.0 +
        std::max(0.0, attack_speed) / 0.5 +
        std::max(0.0, ability_power) / 100.0 +
        std::max(0.0, max_health) / 1000.0 +
        std::max(0.0, armor) / 100.0 +
        std::max(0.0, magic_resist) / 100.0 +
        std::max(0.0, mana) / 100.0 +
        std::max(0.0, critical_strike_chance) / 0.5 +
        std::max(0.0, critical_strike_damage) +
        std::max(0.0, omnivamp) / 0.5 +
        std::max(0.0, damage_amplification) / 0.5 +
        std::max(0.0, damage_reduction) / 0.5;
    return std::clamp(1.0 - std::exp(-raw), 0.0, 1.0);
}

// Versioned shadow component for native board-quality improvement.
 // It is deliberately not routed into PPO until its scale is calibrated against
 // comparable training runs. The score inputs must come from factual native
 // board evaluation, never Evaluator recommendations or ranking outputs.
inline double board_quality_shadow_reward(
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

// Audit-only item projection; it is not an action reward.
inline double item_assignment_quality(
    double immediate_strength, double composition_fit,
    double role_alignment, int stage
) noexcept {
    const double immediate = std::clamp(immediate_strength, 0.0, 1.0);
    const double fit = std::clamp(composition_fit, 0.0, 1.0);
    const double role = std::clamp(role_alignment, 0.0, 1.0);
    const double progress = std::clamp((static_cast<double>(stage) - 1.0) / 6.0, 0.0, 1.0);
    const double composition_weight = 0.70 - 0.55 * progress;
    const double immediate_weight = 1.0 - composition_weight;
    const double long_term_value = 0.70 * fit + 0.30 * role;
    return std::clamp(
        0.28 * (immediate_weight * immediate +
                composition_weight * long_term_value - 0.15),
        -0.03, 0.20);
}

// Audit-only crafting annotation; it does not feed PPO rewards.
inline double item_crafting_bonus(double assignment_quality) noexcept {
    return assignment_quality > 0.0
        ? std::min(0.08, assignment_quality * 0.40)
        : 0.0;
}

} // namespace tft::reward_model
