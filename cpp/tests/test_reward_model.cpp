#include "reward/RewardModel.hpp"
#include "reward/RewardManager.hpp"
#include "strategy/UnitCopyProgress.hpp"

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

    const auto combat_win = RewardManager::calculate_native_combat_reward(true, 3, 0, 0, 2, true);
    require_close(combat_win.total, 2.0 + std::tanh(0.3) + 0.1, "native combat win");
    require_close(combat_win.evidence_accepted ? 1.0 : 0.0, 1.0, "combat accepts resolved native evidence");
    require_close(combat_win.outcome, 2.0, "combat outcome component");
    require_close(combat_win.damage_dealt, std::tanh(0.3), "combat damage component");
    const auto combat_loss = RewardManager::calculate_native_combat_reward(false, 0, 3, 2, 0, true);
    require_close(combat_loss.total, -2.0 - 0.1 - std::tanh(0.2), "native combat loss");
    require_close(combat_loss.enemy_survivors, -0.1, "combat enemy survivor component");
    require_close(RewardManager::calculate_native_combat_reward(true, 3, 0, 0, 2, false).total,
                  0.0, "missing combat evidence is neutral");
    require_close(RewardManager::calculate_native_combat_reward(
                      true, std::numeric_limits<double>::quiet_NaN(), 0, 0, 2, true).total,
                  0.0, "non-finite combat evidence is neutral");

    require_close(placement(1, 8), 1.0, "first place");
    require_close(placement(8, 8), -1.0, "last place");
    require_close(placement(4, 8), 1.0 / 7.0, "middle place");
    require_close(placement(1, 1), 0.0, "single player");

    require_close(item_immediate_strength(
                      100.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
                  1.0 - std::exp(-1.0), "modeled item strength");
    const auto strong_item_assignment = RewardManager::calculate_item_assignment_reward(
        7, 1.0, 1.0, 1.0, 1, true, true);
    require_close(strong_item_assignment.evidence_accepted ? 1.0 : 0.0, 1.0,
                  "successful native item equip accepts evidence");
    require_close(strong_item_assignment.total,
                  0.012 * std::tanh(2.0 * 0.55 * 0.90),
                  "strong item assignment receives bounded positive PPO reward");
    const auto weak_item_assignment = RewardManager::calculate_item_assignment_reward(
        8, 0.0, 0.0, 0.0, 1, true, true);
    require_close(weak_item_assignment.total,
                  0.012 * std::tanh(-2.0 * 0.45 * 0.90),
                  "weak craft-and-equip receives bounded negative PPO reward");
    require_close(RewardManager::calculate_item_assignment_reward(
        8, 1.0, 1.0, 1.0, 1, true, true).total,
        strong_item_assignment.total,
        "craft-and-equip receives no duplicate crafting bonus");
    require_close(RewardManager::calculate_item_assignment_reward(
        7, 1.0, 1.0, 2.0, 1, true, true).total,
        strong_item_assignment.total,
        "item role weights are safely clamped to the normalized range");
    require_close(RewardManager::calculate_item_assignment_reward(
        7, 1.0, 1.0, 1.0, 1, false, true).total,
        0.0, "missing item evidence is neutral");
    require_close(RewardManager::calculate_item_assignment_reward(
        7, 1.0, 1.0, 1.0, 1, true, false).total,
        0.0, "failed item operation is neutral");
    require_close(RewardManager::calculate_item_assignment_reward(
        9, 1.0, 1.0, 1.0, 1, true, true).total,
        0.0, "anvil grant is not an item assignment reward");
    require_close(RewardManager::calculate_item_assignment_reward(
        7, std::numeric_limits<double>::quiet_NaN(), 1.0, 1.0, 1, true, true).total,
        0.0, "invalid item evidence is neutral");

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

    const auto repeated_reroll_without_conversion = RewardManager::calculate_economic_reward(
        1, 2, 1, 0.0, 0.0, 0.75, 0.75, 0.0, 1.25, 3, true);
    require_close(repeated_reroll_without_conversion.shop_opportunity, 0.0,
                  "repeated reroll without additional conversion receives no opportunity bonus");
    require_close(repeated_reroll_without_conversion.interest, -0.01,
                  "repeated reroll still pays its realized interest opportunity cost");
    require_close(repeated_reroll_without_conversion.total, -0.01,
                  "repeated unproductive reroll is accountable without arbitrary per-reroll penalty");

    const auto productive_reroll = RewardManager::calculate_economic_reward(
        1, 5, 5, 0.0, 0.0, 0.25, 0.75, 0.0, 1.25, 3, true);
    require_close(productive_reroll.shop_opportunity,
                  0.02 * std::tanh(0.5 * 1.25 * 0.98),
                  "reroll reward follows actionable shop opportunity and urgency");
    require_close(productive_reroll.interest, 0.0,
                  "reroll does not reward raw gold reserve");

    const auto productive_reroll_crosses_interest = RewardManager::calculate_economic_reward(
        1, 2, 1, 0.0, 0.0, 0.25, 0.75, 0.0, 1.25, 3, true);
    require_close(productive_reroll_crosses_interest.interest, -0.01,
                  "productive reroll accounts for interest sacrificed");
    require_close(productive_reroll_crosses_interest.shop_opportunity > 0.0 ? 1.0 : 0.0,
                  1.0, "productive reroll retains its independent shop-opportunity value");
    const auto preserve_gold = RewardManager::calculate_economic_reward(
        6, 2, 2, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 3, true);
    require_close(preserve_gold.total, 0.0,
                  "saving remains neutral when no actionable reserve-safe purchase exists");
    const auto pass_with_actionable_upgrade = RewardManager::calculate_economic_reward(
        6, 2, 2, 0.0, 0.0, 0.75, 0.0, 0.0, 1.0, 3, true);
    require_close(pass_with_actionable_upgrade.shop_opportunity,
                  -0.01 * std::tanh(0.75 * 0.98),
                  "passing a concrete reserve-safe upgrade opportunity receives bounded negative feedback");
    require_close(pass_with_actionable_upgrade.interest, 0.0,
                  "PASS opportunity feedback does not fabricate an interest change");
    const auto urgent_pass_with_opportunity = RewardManager::calculate_economic_reward(
        6, 2, 2, 0.0, 0.0, 0.75, 0.0, 0.0, 1.5, 3, true);
    require_close(urgent_pass_with_opportunity.shop_opportunity <
                      pass_with_actionable_upgrade.shop_opportunity ? 1.0 : 0.0,
                  1.0,
                  "urgent board pressure increases the cost of ignoring an actionable upgrade");
    const auto pass_with_missing_evidence = RewardManager::calculate_economic_reward(
        6, 2, 2, 0.0, 0.0, 0.75, 0.0, 0.0, 1.0, 3, false);
    require_close(pass_with_missing_evidence.total, 0.0,
                  "PASS remains neutral when native shop evidence is unavailable");

    const auto productive_xp = RewardManager::calculate_economic_reward(
        2, 2, 1, 0.2, 0.6, 0.0, 0.0, 1.0, 1.5, 1, true);
    require_close(productive_xp.xp,
                  0.015 * std::tanh(0.4 * 1.0 * 1.5 * 0.90),
                  "XP reward requires productive capacity pressure");
    const auto unproductive_xp = RewardManager::calculate_economic_reward(
        2, 2, 1, 0.2, 0.6, 0.0, 0.0, 0.0, 1.5, 1, true);
    require_close(unproductive_xp.xp, 0.0,
                  "XP progress reward still requires productive capacity pressure");
    require_close(unproductive_xp.interest, -0.01,
                  "XP purchase records sacrificed interest without a waiting reserve");
    require_close(unproductive_xp.total, -0.01,
                  "unproductive XP spend remains accountable for lost interest");

    const auto productive_xp_loses_interest = RewardManager::calculate_economic_reward(
        2, 2, 1, 0.2, 0.6, 0.0, 0.0, 1.0, 1.5, 1, true);
    require_close(productive_xp_loses_interest.interest, -0.01,
                  "productive XP purchase retains its independent interest cost");
    require_close(productive_xp_loses_interest.total,
                  productive_xp_loses_interest.xp - 0.01,
                  "XP progress and interest cost are both attributed exactly once");

    const auto sale_interest = RewardManager::calculate_economic_reward(
        5, 0, 1, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(sale_interest.total, 0.01,
                  "sale reward reflects only realized interest threshold");

    const auto purchase_without_interest_change = RewardManager::calculate_economic_reward(
        0, 2, 2, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 1, true);
    require_close(purchase_without_interest_change.total, 0.0,
                  "purchase alone without realized board or interest benefit is neutral");

    const auto urgent_purchase = RewardManager::calculate_board_quality_shadow_reward(
        0.10, 0.70, 3, 3);
    require_close(urgent_purchase > 0.0 ? 1.0 : 0.0, 1.0,
                  "immediate stabilization can offset a real interest sacrifice");
    require_close(purchase_interest.interest + urgent_purchase > 0.0 ? 1.0 : 0.0,
                  1.0, "board stabilization and interest preservation remain separate signals");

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


    const auto opportunity_preferred = RewardManager::calculate_native_opportunity_cost_reward(
        0, 1.0, 1.0 / 3.0, 2, true, true, true);
    require_close(opportunity_preferred.evidence_accepted ? 1.0 : 0.0, 1.0,
                  "opportunity cost accepts same-snapshot legal BUY alternatives");
    require_close(opportunity_preferred.total,
                  0.01 * std::tanh(2.0 * (2.0 / 3.0)),
                  "opportunity reward compares selected and best forgone copy progress");
    const auto opportunity_worse = RewardManager::calculate_native_opportunity_cost_reward(
        0, 1.0 / 3.0, 1.0, 1, true, true, true);
    require_close(opportunity_worse.total,
                  -0.01 * std::tanh(2.0 * (2.0 / 3.0)),
                  "choosing a lower-value legal copy opportunity is penalized");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        1, 0.8, 0.2, 1, true, true, true).total, 0.0,
        "reroll does not reuse the BUY-only shop opportunity-cost reward");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        2, 0.8, 0.2, 1, true, true, true).total, 0.0,
        "XP does not double count the BUY-only shop opportunity-cost reward");
    const auto acquisition_first_copy = RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0, false, true, true, true);
    require_close(acquisition_first_copy.evidence_accepted ? 1.0 : 0.0, 1.0,
                  "acquisition reward accepts successful buy without planner evidence or alternatives");
    require_close(acquisition_first_copy.effective_value, 7.0 / 60.0,
                  "unrelated first copy receives only conservative base value");
    require_close(acquisition_first_copy.total, 0.01 * std::tanh(7.0 / 30.0),
                  "unrelated first-copy reward is reduced rather than gated");
    const auto composition_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 1.0, 0.0, 0.0, 0.0, true, true, true, true);
    require_close(composition_acquisition.effective_value, 1.0 / 3.0,
                  "active composition fit restores full copy-progress value");
    const auto intent_context_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 1.0, 0.0, 0.0, true, true, true, true);
    require_close(intent_context_acquisition.effective_value, 0.16,
                  "valid planner intent modifies acquisition value without gating the purchase");
    require_close(RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0, false, true, true, false).total, 0.0,
        "failed buy has neutral acquisition reward");
    require_close(RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0, false, false, false, true).total, 0.0,
        "missing acquisition evidence is neutral");
    require_close(RewardManager::calculate_native_acquisition_reward(
        1, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0, false, true, true, true).total, 0.0,
        "non-buy action has neutral acquisition reward");

    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.5, 0.5, 1, true, true, true).total,
        0.0, "equal alternatives are neutral");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        0, 1.0, 0.0, 0, true, true, true).total,
        0.0, "single available BUY has no forgone alternative");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        1, 0.0, 1.0, 1, false, true, true).total,
        0.0, "reroll is not compared against a non-comparable BUY score");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        0, 1.0, 0.0, 1, true, true, false).total,
        0.0, "failed purchase cannot receive opportunity reward");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        0, std::numeric_limits<double>::quiet_NaN(), 0.0, 1, true, true, true).total,
        0.0, "non-finite opportunity evidence remains neutral");
    require_close(RewardManager::calculate_native_opportunity_cost_reward(
        0, 1.0, 0.0, 1, true, true, true).total <= 0.01 ? 1.0 : 0.0,
        1.0, "opportunity reward is bounded");

    const auto unit_pair_formed = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 1, 0, 0}, {0, 2, 0, 0}, 1.0, false, false, true);
    require_close(unit_pair_formed.evidence_accepted ? 1.0 : 0.0, 1.0,
                  "unit progression accepts a successful native buy transition");
    require_close(unit_pair_formed.progress_delta, 1.0 / 9.0,
                  "unit progression records partial copy progress");
    require_close(unit_pair_formed.pair_formed ? 1.0 : 0.0, 1.0,
                  "second matching copy forms a measurable pair");
    require_close(unit_pair_formed.total, 0.0,
                  "pair formation is attributed without duplicating acquisition reward");

    const auto unit_two_star_upgrade = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 2, 0, 0}, {0, 0, 1, 0}, 1.0, false, false, true);
    require_close(unit_two_star_upgrade.upgrade_completed ? 1.0 : 0.0, 1.0,
                  "third one-star copy recognizes completed two-star upgrade");
    require_close(unit_two_star_upgrade.total, 0.0,
                  "completed star upgrade is attributed without duplicating acquisition reward");

    const auto unit_three_star_upgrade = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 0, 2, 0}, {0, 0, 0, 1}, 1.0, false, false, true);
    require_close(unit_three_star_upgrade.upgrade_completed ? 1.0 : 0.0, 1.0,
                  "three two-star copies recognize completed three-star upgrade");
    require_close(unit_three_star_upgrade.total, 0.0,
                  "three-star upgrade attribution does not double-pay acquisition");

    const auto mixed_star_progress = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 2, 1, 0}, {0, 2, 1, 0}, 1.0, false, false, true);
    require_close(mixed_star_progress.progress_before, 5.0 / 9.0,
                  "mixed star tiers preserve their distinct physical copy values");
    require_close(mixed_star_progress.total, 0.0,
                  "unchanged mixed-star state is neutral and never double counted");

    const auto broken_pair_sale = RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 2, 0, 0}, {0, 1, 0, 0}, 1.0, false, false, true);
    require_close(broken_pair_sale.pair_broken ? 1.0 : 0.0, 1.0,
                  "selling one copy that breaks a pair is detected");
    require_close(broken_pair_sale.total, -0.002,
                  "breaking a pair receives a bounded sale penalty");

    const auto lone_copy_sale = RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 1, 0, 0}, {0, 0, 0, 0}, 1.0, false, false, true);
    require_close(lone_copy_sale.total, 0.0,
                  "selling a lone unpaired one-star copy is not penalized by raw count");

    const auto upgraded_copy_sale = RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 0, 1, 0}, {0, 0, 0, 0}, 1.0, false, false, true);
    require_close(upgraded_copy_sale.upgraded_unit_removed ? 1.0 : 0.0, 1.0,
                  "selling an upgraded unit is distinguished from a redundant copy");
    require_close(upgraded_copy_sale.total, -0.003,
                  "removing an upgraded unit receives bounded preservation penalty");

    const auto restricted_pair_sale = RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 2, 0, 0}, {0, 1, 0, 0}, 1.25, true, false, true);
    require_close(restricted_pair_sale.total, -0.00375,
                  "fresh strategic and equipped-item restrictions shape a real pair-loss penalty");

    const auto bench_capacity_sale = RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 1, 0, 0}, {0, 0, 0, 0}, 1.0, false, true, true);
    require_close(bench_capacity_sale.bench_capacity_relieved ? 1.0 : 0.0, 1.0,
                  "sale records that a full bench capacity slot was genuinely freed");
    require_close(bench_capacity_sale.total, 0.001,
                  "freeing a full bench slot receives a small bounded benefit");

    const auto failed_progression = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 1, 0, 0}, {0, 2, 0, 0}, 1.0, false, false, false);
    require_close(failed_progression.total, 0.0,
                  "failed purchase cannot receive unit progression reward");
    require_close(failed_progression.evidence_accepted ? 1.0 : 0.0, 0.0,
                  "failed purchase exposes no accepted progression evidence");
    require_close(failed_progression.champion_id, -1.0,
                  "failed purchase resets champion identity to neutral");
    require_close(RewardManager::calculate_native_unit_progression_reward(
        0, -1, {0, 1, 0, 0}, {0, 2, 0, 0}, 1.0, false, false, true).total,
        0.0, "missing champion identity leaves progression neutral");
    require_close(RewardManager::calculate_native_unit_progression_reward(
        5, 42, {0, 2, 0, 0}, {0, 1, 0, 0}, 2.0, false, false, true).total,
        0.0, "invalid strategic context multiplier leaves progression neutral");

    const auto copy_value_no_owned = tft::strategy::marginal_one_star_copy_opportunity_value(
        {0, 0, 0, 0}, 0);
    const auto copy_value_near_upgrade = tft::strategy::marginal_one_star_copy_opportunity_value(
        {0, 2, 0, 0}, 1);
    require_close(copy_value_no_owned, 1.0 / 3.0,
                  "first copy contributes one third of a 2-star recipe");
    require_close(copy_value_near_upgrade, 1.0,
                  "third matching 1-star copy completes the upgrade recipe");

    const auto native_stable = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {"Bruiser", "Invoker"}, true, true, false, false);
    require_close(native_stable.continuity, 0.002, "native stable trait direction receives continuity reward");
    const auto native_pivot = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {"Bruiser", "Duelist"}, true, true, false, false);
    require_close(native_pivot.justified_pivot, 0.006, "native pivot with replacement active trait is rewarded");
    const auto native_unproductive = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser", "Invoker"}, {}, true, true, true, false);
    require_close(native_unproductive.unproductive_pivot, -0.006, "repeated native pivot without replacement trait is penalized");
    const auto native_nonviable = RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {}, true, true, false, true);
    require_close(native_nonviable.nonviable_persistence, -0.004, "confirmed persistence without active trait direction is penalized");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {}, true, true, false, false).total, 0.0, "single ambiguous pivot remains neutral");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {"Bruiser"}, false, true, false, false).total, 0.0, "missing native strategic evidence remains neutral");
    require_close(RewardManager::calculate_native_strategic_coherence_reward(
        {"Bruiser"}, {"Bruiser"}, true, false, false, false).total, 0.0, "unchanged board does not farm continuity reward");

    const auto first_no_effect = RewardManager::calculate_action_efficiency_reward(0, true);
    require_close(first_no_effect.total, 0.0,
                  "first native no-effect action is neutral");
    const auto second_no_effect = RewardManager::calculate_action_efficiency_reward(1, true);
    require_close(second_no_effect.total, 0.0,
                  "second exact native no-effect action is neutral");
    const auto third_no_effect = RewardManager::calculate_action_efficiency_reward(2, true);
    require_close(third_no_effect.evidence_accepted ? 1.0 : 0.0, 1.0,
                  "third exact native no-effect action accepts evidence");
    require_close(third_no_effect.total, -0.002,
                  "third exact native no-effect action receives initial bounded penalty");
    require_close(RewardManager::calculate_action_efficiency_reward(3, true).total, -0.004,
                  "fourth exact native no-effect action increases penalty conservatively");
    require_close(RewardManager::calculate_action_efficiency_reward(4, true).total, -0.006,
                  "fifth exact native no-effect action reaches penalty cap");
    require_close(RewardManager::calculate_action_efficiency_reward(100, true).total, -0.006,
                  "action-efficiency penalty remains bounded");
    require_close(RewardManager::calculate_action_efficiency_reward(8, false).total, 0.0,
                  "blocked or otherwise ineligible action remains neutral");


    // Integrated investment scenarios reuse the existing RewardManager owners.
    // Gold balance is scenario context only; no component receives a 50-gold target.
    const auto above_50_gold_before = 70;
    const auto above_50_economy = RewardManager::calculate_economic_reward(
        0, 5, 4, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 4, true);
    const auto above_50_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 0.9, 1.0, 1.0, 0.8, 0.8, true, true, true, true);
    const auto above_50_opportunity = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.9, 0.2, 1, true, true, true);
    const auto above_50_board = RewardManager::calculate_board_quality_shadow_reward(
        -0.2, 0.7, 5, 4);
    const double above_50_investment_total = above_50_economy.total +
        above_50_acquisition.total + above_50_opportunity.total + above_50_board;
    require_close(above_50_gold_before > 50 ? 1.0 : 0.0, 1.0,
                  "useful investment scenario spends from above 50 gold");
    require_close(above_50_investment_total > 0.0 ? 1.0 : 0.0, 1.0,
                  "useful investment above 50 is positive after interest cost");

    const auto below_50_gold_before = 49;
    const auto below_50_economy = RewardManager::calculate_economic_reward(
        0, 4, 3, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 4, true);
    const auto below_50_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 0.85, 1.0, 0.9, 0.8, 0.8, true, true, true, true);
    const auto below_50_opportunity = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.85, 0.25, 1, true, true, true);
    const auto below_50_board = RewardManager::calculate_board_quality_shadow_reward(
        -0.2, 0.6, 5, 4);
    const double below_50_investment_total = below_50_economy.total +
        below_50_acquisition.total + below_50_opportunity.total + below_50_board;
    require_close(below_50_gold_before < 50 ? 1.0 : 0.0, 1.0,
                  "justified investment scenario spends from below 50 gold");
    require_close(below_50_investment_total > 0.0 ? 1.0 : 0.0, 1.0,
                  "strategic benefit can outweigh interest sacrificed below 50");

    const auto wasteful_gold_before = 80;
    const auto wasteful_economy = RewardManager::calculate_economic_reward(
        0, 5, 4, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 4, true);
    const auto wasteful_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0, false, true, true, true);
    const auto wasteful_opportunity = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.1, 0.9, 1, true, true, true);
    const auto wasteful_board = RewardManager::calculate_board_quality_shadow_reward(
        0.3, 0.1, 5, 4);
    const double wasteful_investment_total = wasteful_economy.total +
        wasteful_acquisition.total + wasteful_opportunity.total + wasteful_board;
    require_close(wasteful_gold_before > 50 ? 1.0 : 0.0, 1.0,
                  "wasteful investment scenario spends excess gold");
    require_close(wasteful_investment_total < 0.0 ? 1.0 : 0.0, 1.0,
                  "weak purchase with better forgone alternative and board regression is negative");

    const auto preferred_offer = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.9, 0.2, 3, true, true, true);
    const auto inferior_offer = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.2, 0.9, 3, true, true, true);
    const auto no_competing_offer = RewardManager::calculate_native_opportunity_cost_reward(
        0, 0.9, 0.2, 0, true, true, true);
    require_close(preferred_offer.total > 0.0 ? 1.0 : 0.0, 1.0,
                  "selected buy beats all competing native offers and receives positive relative value");
    require_close(inferior_offer.total < 0.0 ? 1.0 : 0.0, 1.0,
                  "selected buy loses to the best forgone native offer and receives negative relative value");
    require_close(preferred_offer.margin, 0.7,
                  "opportunity margin is selected value minus best competing offer");
    require_close(no_competing_offer.evidence_accepted ? 1.0 : 0.0, 0.0,
                  "missing competing offers cannot manufacture opportunity-cost evidence");
    require_close(no_competing_offer.total, 0.0,
                  "opportunity cost remains neutral when the native alternatives are unavailable");

    const auto retain_excess_without_opportunity = RewardManager::calculate_economic_reward(
        6, 5, 5, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 4, true);
    require_close(retain_excess_without_opportunity.total, 0.0,
                  "retaining excess with no valid investment remains neutral");
    const auto retain_excess_while_losing = RewardManager::calculate_native_combat_reward(
        false, 0.0, 4.0, 2, 0, true);
    require_close(retain_excess_while_losing.total < 0.0 ? 1.0 : 0.0, 1.0,
                  "combat loss remains negative feedback rather than a gold-balance penalty");

    const auto first_copy_progress = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 0, 0, 0}, {0, 1, 0, 0}, 1.0, false, false, true);
    require_close(RewardManager::has_observed_acquisition_progress(first_copy_progress) ? 1.0 : 0.0,
                  1.0, "first physical copy is measurable acquisition progress");

    require_close(RewardManager::has_observed_acquisition_progress(unit_pair_formed) ? 1.0 : 0.0,
                  1.0, "second physical copy qualifies as acquisition progress");

    require_close(unit_two_star_upgrade.progress_delta, 1.0 / 9.0,
                  "third purchased copy remains visible in equivalent physical-copy delta");
    require_close(RewardManager::has_observed_acquisition_progress(unit_two_star_upgrade) ? 1.0 : 0.0,
                  1.0, "completed two-star merge qualifies through its positive physical-copy delta");

    const auto purchase_without_progress = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 1, 0, 0}, {0, 1, 0, 0}, 1.0, false, false, true);
    require_close(purchase_without_progress.evidence_accepted ? 1.0 : 0.0,
                  1.0, "native physical snapshot can be valid without a copy delta");
    require_close(RewardManager::has_observed_acquisition_progress(purchase_without_progress) ? 1.0 : 0.0,
                  0.0, "purchase with no physical copy or upgrade progress cannot earn acquisition reward");

    const auto no_progress_acquisition = RewardManager::calculate_native_acquisition_reward(
        0, 1.0 / 3.0, 0.0, 0.0, 0.0, 0.0,
        false, true, RewardManager::has_observed_acquisition_progress(purchase_without_progress), true);
    require_close(no_progress_acquisition.evidence_accepted ? 1.0 : 0.0,
                  0.0, "successful BUY candidate without physical progress is not acquisition evidence");
    require_close(no_progress_acquisition.total, 0.0,
                  "successful purchase without observed progression receives no acquisition reward");

    const auto missing_progress_evidence = RewardManager::calculate_native_unit_progression_reward(
        0, 42, {0, 1, 0, 0}, {0, 1, 0, 0}, 1.0, false, false, false);
    require_close(RewardManager::has_observed_acquisition_progress(missing_progress_evidence) ? 1.0 : 0.0,
                  0.0, "missing native progression evidence cannot earn acquisition reward");

    std::cout << "[OK] Native reward helpers\n";
    return EXIT_SUCCESS;
}
