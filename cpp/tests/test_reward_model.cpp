#include "reward/RewardModel.hpp"
#include "reward/RewardManager.hpp"

#include <cmath>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <string>

namespace {
void require_close(double actual, double expected, const std::string& name) {
    if (std::abs(actual - expected) > 1e-9) {
        std::cerr << "[FAIL] " << name << ": actual=" << actual
                  << ", expected=" << expected << '\n';
        std::exit(EXIT_FAILURE);
    }
}
}

int main() {
    using namespace tft::reward_model;
    using tft::RewardManager;

    require_close(combat(true, 3, 0, 0, 2),
                  2.0 + std::tanh(0.3) + 0.1, "combat win");
    require_close(combat(false, 0, 3, 2, 0),
                  -2.0 - 0.1 - std::tanh(0.2), "combat loss");

    require_close(placement(1, 8), 1.0, "first place");
    require_close(placement(8, 8), -1.0, "last place");
    require_close(placement(4, 8), 1.0 / 7.0, "middle place");
    require_close(placement(1, 1), 0.0, "single player");

    require_close(item_immediate_strength(
                      100.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
                  1.0 - std::exp(-1.0), "modeled item strength");
    require_close(item_assignment_quality(0.0, 0.0, 0.0, 1),
                  -0.03, "item assignment audit projection");
    require_close(item_crafting_bonus(0.10), 0.04,
                  "item crafting audit annotation");
    require_close(item_crafting_bonus(0.0), 0.0,
                  "non-positive crafting annotation");

    require_close(RewardManager::calculate_board_quality_score(0.0, 0.0, 0.0),
                  0.0, "neutral board quality potential");
    require_close(RewardManager::calculate_board_quality_score(1.0, 0.0, 0.0),
                  0.40 * std::tanh(1.0),
                  "board quality potential weights positional evidence");
    require_close(RewardManager::calculate_board_quality_score(
                      100.0, 100.0, 100.0),
                  1.0, "board quality potential is bounded");
    require_close(RewardManager::calculate_board_quality_score(
                      std::numeric_limits<double>::quiet_NaN(), 0.0, 0.0),
                  0.0, "invalid board quality potential is neutral");

    require_close(RewardManager::calculate_RewardManager::calculate_board_quality_shadow_reward(0.2, 0.8, 0, 1),
                  0.10 * std::tanh(0.6 * 0.90),
                  "board quality improvement shadow reward");
    require_close(RewardManager::calculate_board_quality_shadow_reward(0.8, 0.2, 0, 1),
                  -0.10 * std::tanh(0.6 * 0.90),
                  "board quality regression shadow reward");
    require_close(RewardManager::calculate_board_quality_shadow_reward(0.5, 0.5, 0, 3),
                  0.0, "neutral board quality transition");
    require_close(RewardManager::calculate_board_quality_shadow_reward(0.2, 0.8, 20, 1),
                  0.5 * RewardManager::calculate_board_quality_shadow_reward(0.2, 0.8, 0, 1),
                  "board quality reward accounts for action cost");
    require_close(
        std::abs(RewardManager::calculate_board_quality_shadow_reward(-100.0, 100.0, 0, 100)) <= 0.10
            ? 1.0 : 0.0,
        1.0, "board quality reward is bounded");
    require_close(RewardManager::calculate_board_quality_shadow_reward(
                      std::numeric_limits<double>::quiet_NaN(), 0.8, 0, 1),
                  0.0, "invalid board quality evidence is neutral");
    require_close(RewardManager::calculate_board_quality_shadow_reward(0.2, 0.8, -1, 1),
                  0.0, "invalid action cost is neutral");

    std::cout << "[OK] Native reward helpers\n";
    return EXIT_SUCCESS;
}
