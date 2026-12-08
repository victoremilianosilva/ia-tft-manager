#pragma once

#include <algorithm>
#include <cmath>
#include <cstdint>

namespace tft::reward_model {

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

} // namespace tft::reward_model
