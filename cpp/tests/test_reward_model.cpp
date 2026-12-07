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

    require_close(RewardManager::calculate_board_quality_shadow_reward(0.2, 0.8, 0, 1),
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

    const auto purchase_interest = RewardManager::calculate_economic_reward(
        0, 2, 1, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(purchase_interest.interest, -0.01,
                  "purchase records exact lost interest threshold");
    require_close(purchase_interest.total, -0.01,
                  "purchase economy reward uses realized interest only");

    const auto unproductive_reroll = RewardManager::calculate_economic_reward(
        1, 5, 4, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(unproductive_reroll.total, 0.0,
                  "reroll without actionable candidates is neutral");

    const auto productive_reroll = RewardManager::calculate_economic_reward(
        1, 5, 5, 0.0, 0.0, 0.25, 0.75, 0.0, 1.25, 3, true);
    require_close(productive_reroll.shop_opportunity,
                  0.02 * std::tanh(0.5 * 1.25 * 0.98),
                  "reroll reward follows actionable shop opportunity and urgency");
    require_close(productive_reroll.interest, 0.0,
                  "reroll does not reward raw gold reserve");

    const auto productive_xp = RewardManager::calculate_economic_reward(
        2, 2, 1, 0.2, 0.6, 0.0, 0.0, 1.0, 1.5, 1, true);
    require_close(productive_xp.xp,
                  0.015 * std::tanh(0.4 * 1.0 * 1.5 * 0.90),
                  "XP reward requires productive capacity pressure");
    const auto unproductive_xp = RewardManager::calculate_economic_reward(
        2, 2, 1, 0.2, 0.6, 0.0, 0.0, 0.0, 1.5, 1, true);
    require_close(unproductive_xp.total, 0.0,
                  "XP purchase without board capacity demand is neutral");

    const auto sale_interest = RewardManager::calculate_economic_reward(
        5, 0, 1, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(sale_interest.total, 0.01,
                  "sale reward reflects only realized interest threshold");

    const auto purchase_without_interest_change = RewardManager::calculate_economic_reward(
        0, 2, 2, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(purchase_without_interest_change.total, 0.0,
                  "purchase alone without realized board or interest benefit is neutral");

    const auto passive_gold_accumulation = RewardManager::calculate_economic_reward(
        6, 0, 5, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(passive_gold_accumulation.total, 0.0,
                  "passive gold accumulation is not an action reward");

    const auto routine_stabilization = RewardManager::calculate_economic_reward(
        1, 5, 5, 0.0, 0.0, 0.25, 0.75, 0.0, 1.0, 3, true);
    const auto urgent_stabilization = RewardManager::calculate_economic_reward(
        1, 5, 5, 0.0, 0.0, 0.25, 0.75, 0.0, 1.5, 3, true);
    require_close(urgent_stabilization.shop_opportunity >
                      routine_stabilization.shop_opportunity ? 1.0 : 0.0,
                  1.0,
                  "urgent stabilization must increase the value of a real upgrade opportunity");

    const auto invalid_economy = RewardManager::calculate_economic_reward(
        1, 0, 1, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, false);
    require_close(invalid_economy.total, 0.0,
                  "missing economic evidence is neutral");

    require_close(
        std::abs(RewardManager::calculate_economic_reward(
            1, 0, 5, 0.0, 0.0, 0.0, 1.0, 0.0, 1.5, 100, true).total) <= 0.05
            ? 1.0 : 0.0,
        1.0, "economic reward is bounded");


    // Strategic coherence is PPO-intent-only and neutral without aligned facts.
    using CoherenceInput = tft::StrategicCoherenceRewardInput;
    using CoherenceEvidence = tft::StrategicCoherenceEvidence;
    const auto stable_direction = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 12, "ppo:frontline-carry", "ppo:frontline-carry",
                      CoherenceEvidence::Viable, true, false, false, false});
    require_close(stable_direction.continuity, 0.005,
                  "viable PPO direction receives bounded continuity reward");
    require_close(stable_direction.total, 0.005,
                  "strategic continuity is explicitly decomposed");

    const auto justified_pivot = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 13, "ppo:backline-carry", "ppo:frontline-carry",
                      CoherenceEvidence::Transition, true, true, false, false});
    require_close(justified_pivot.justified_pivot, 0.010,
                  "factually confirmed PPO pivot is rewarded");

    const auto unproductive_pivot = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 14, "ppo:third-direction", "ppo:backline-carry",
                      CoherenceEvidence::Transition, true, false, true, false});
    require_close(unproductive_pivot.unproductive_pivot, -0.010,
                  "confirmed unproductive pivot is penalized");

    const auto nonviable_persistence = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 15, "ppo:third-direction", "ppo:third-direction",
                      CoherenceEvidence::NonViable, true, false, false, true});
    require_close(nonviable_persistence.nonviable_persistence, -0.010,
                  "confirmed persistence in nonviable direction is penalized");

    const auto ambiguous_direction = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 16, "ppo:third-direction", "ppo:third-direction",
                      CoherenceEvidence::Ambiguous, true, false, false, false});
    require_close(ambiguous_direction.total, 0.0,
                  "ambiguous strategic evidence remains neutral");
    const auto missing_identity = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 17, "ppo:third-direction", "ppo:third-direction",
                      CoherenceEvidence::Viable, false, false, false, false});
    require_close(missing_identity.total, 0.0,
                  "unmatched native evidence remains neutral");
    const auto missing_ppo_intent = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 18, "", "", CoherenceEvidence::Viable,
                      true, false, false, false});
    require_close(missing_ppo_intent.total, 0.0,
                  "missing PPO-owned direction remains neutral");
    const auto evaluator_cannot_be_used = RewardManager::calculate_strategic_coherence_reward(
        CoherenceInput{7, 2, 19, "ppo:own-direction", "ppo:own-direction",
                      CoherenceEvidence::Missing, true, false, false, false});
    require_close(evaluator_cannot_be_used.total, 0.0,
                  "absence of PPO-owned evidence cannot be replaced by evaluator output");
    require_close(
        std::abs(RewardManager::calculate_strategic_coherence_reward(
            CoherenceInput{7, 2, 20, "ppo:new", "ppo:old",
                          CoherenceEvidence::Transition, true, true, true, true}).total) <= 0.02
            ? 1.0 : 0.0,
        1.0, "strategic coherence reward is bounded");

    const auto native_stable = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {"Bruiser", "Invoker"}, true, true, false);
    require_close(native_stable.continuity, 0.002, "native stable trait direction receives continuity reward");
    const auto native_pivot = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {"Bruiser", "Duelist"}, true, true, false);
    require_close(native_pivot.justified_pivot, 0.006, "native pivot with replacement active trait is rewarded");
    const auto native_unproductive = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {"Bruiser"}, true, true, true);
    require_close(native_unproductive.unproductive_pivot, -0.006, "repeated native pivot without replacement trait is penalized");
    const auto native_nonviable = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {}, true, true, true);
    require_close(native_nonviable.nonviable_persistence, -0.004, "confirmed persistence without active trait direction is penalized");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {}, true, true, false).total, 0.0, "single ambiguous pivot remains neutral");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {"Bruiser"}, false, true, false).total, 0.0, "missing native strategic evidence remains neutral");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {"Bruiser"}, true, false, false).total, 0.0, "unchanged board does not farm continuity reward");

    std::cout << "[OK] Native reward helpers\n";
    return EXIT_SUCCESS;
}
