#include "strategy/InitialStrategicDirectionDiscovery.hpp"

#include <cassert>
#include <iostream>

using namespace tft::strategy;

static DirectionDiscoveryUnit unit(
    int id, std::vector<std::string> traits, int copies = 1,
    bool board = false, bool bench = false, bool shop = false,
    bool carry = false, bool core = false, double contribution = 0.0,
    int cost = 1) {
    DirectionDiscoveryUnit u;
    u.champion_id = id;
    u.cost = cost;
    u.copies_owned = copies;
    u.copies_by_star[1] = copies;
    u.on_board = board;
    u.on_bench = bench;
    u.in_shop = shop;
    u.carry_potential = carry;
    u.core_potential = core;
    u.core_potential_available = core;
    u.board_contribution = contribution;
    u.traits = std::move(traits);
    return u;
}

int main() {
    InitialStrategicDirectionDiscovery discovery;

    // Cheap early pairs are valid direction evidence; no 4/5-cost gate.
    DirectionDiscoveryInput early;
    early.round = 3;
    early.units = {
        unit(1, {"Bruiser"}, 2, false, true, false, false, true, 0.0, 1),
        unit(2, {"Bruiser"}, 1, true, false, false, false, false, 3.0, 2)
    };
    early.trait_thresholds = {{"Bruiser", 2}};
    auto result = discovery.evaluate(early);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(!result.hypotheses.empty());
    assert(result.hypotheses.front().anchor.direction == "Bruiser");
    assert(result.hypotheses.front().anchor.confidence > 0.0);
    assert(std::find(result.hypotheses.front().anchor.evidence.begin(),
        result.hypotheses.front().anchor.evidence.end(),
        StrategicAnchorEvidenceKind::BoardUnit) !=
        result.hypotheses.front().anchor.evidence.end());
    assert(std::find(result.hypotheses.front().anchor.evidence.begin(),
        result.hypotheses.front().anchor.evidence.end(),
        StrategicAnchorEvidenceKind::BenchUnit) !=
        result.hypotheses.front().anchor.evidence.end());

    // A potential carry need not already be two-star, but needs owned support.
    DirectionDiscoveryInput carry;
    carry.units = {
        unit(10, {"Invoker"}, 1, true, false, false, true, true, 2.0, 4),
        unit(11, {"Invoker"}, 1, false, true, false, false, false, 0.0, 2)
    };
    carry.trait_thresholds = {{"Invoker", 2}};
    result = discovery.evaluate(carry);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(result.hypotheses.front().anchor.direction == "Invoker");

    // Unknown core potential must not be converted into an observed false or a score bonus.
    DirectionDiscoveryInput core_unknown;
    core_unknown.units = {
        unit(12, {"CoreTest"}, 2, true, false, false, false, false, 1.0, 2),
        unit(13, {"CoreTest"}, 1, false, true, false, false, false, 0.0, 2)
    };
    auto observed_false = core_unknown;
    for (auto& item : observed_false.units) item.core_potential_available = true;
    result = discovery.evaluate(core_unknown);
    const auto unknown_core_score = result.hypotheses.front().score;
    result = discovery.evaluate(observed_false);
    assert(!result.hypotheses.empty());
    assert(result.hypotheses.front().score == unknown_core_score);

    // A 2-star plus two 1-star copies is not a completed next-star pair.
    DirectionDiscoveryInput mixed_tiers;
    auto mixed_unit = unit(14, {"Mixed"}, 5, true, false, false, false, false, 2.0, 3);
    mixed_unit.star = 2;
    mixed_unit.copies_by_star = {0, 2, 1, 0};
    mixed_tiers.units = {mixed_unit};
    result = discovery.evaluate(mixed_tiers);
    assert(result.status == DirectionDiscoveryStatus::InsufficientEvidence);
    mixed_tiers.units[0].copies_by_star[1] = 3;
    result = discovery.evaluate(mixed_tiers);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);

    // Evidence spread across board, bench and shop can complete a trait.
    DirectionDiscoveryInput spread;
    spread.gold_available = 10; // Shop evidence is actionable only when affordable.
    spread.units = {
        unit(20, {"Arcanist"}, 1, true),
        unit(21, {"Arcanist"}, 1, false, true),
        unit(22, {"Arcanist"}, 0, false, false, true)
    };
    spread.trait_thresholds = {{"Arcanist", 3}};
    result = discovery.evaluate(spread);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(result.hypotheses.front().synergy_reachable);
    assert(result.hypotheses.front().synergy_owned_count == 2);
    assert(result.hypotheses.front().synergy_reachable_count == 3);
    assert(std::find(result.hypotheses.front().anchor.evidence.begin(),
        result.hypotheses.front().anchor.evidence.end(),
        StrategicAnchorEvidenceKind::ShopOffer) !=
        result.hypotheses.front().anchor.evidence.end());

    // One owned unit plus a distinct, same-trait legal shop unit is
    // enough to establish an actionable early direction; the shop unit is
    // not miscounted as already owned.
    DirectionDiscoveryInput shop_assisted;
    shop_assisted.round = 2;
    shop_assisted.gold_available = 10;
    shop_assisted.units = {
        unit(23, {"ShopStart"}, 1, true, false, false, false, false, 2.0, 2),
        unit(24, {"ShopStart"}, 0, false, false, true, false, false, 0.0, 2)
    };
    result = discovery.evaluate(shop_assisted);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(result.hypotheses.front().anchor.direction == "ShopStart");
    assert(result.hypotheses.front().supporting_unit_count == 1);
    assert(result.hypotheses.front().synergy_owned_count == 1);
    assert(result.hypotheses.front().synergy_reachable_count == 2);
    assert(result.hypotheses.front().synergy_reachable);

    // A legal same-champion shop copy can also make an owned singleton a
    // concrete copy-progression anchor without inventing a second trait unit.
    DirectionDiscoveryInput shop_pair;
    shop_pair.gold_available = 10;
    shop_pair.units = {
        unit(25, {"CopyStart"}, 1, true, false, true, false, false, 1.0, 2)
    };
    result = discovery.evaluate(shop_pair);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(result.hypotheses.front().anchor.direction == "CopyStart");
    assert(result.hypotheses.front().synergy_owned_count == 1);
    assert(result.hypotheses.front().synergy_reachable_count == 1);

    auto unaffordable_shop_pair = shop_pair;
    unaffordable_shop_pair.gold_available = 1;
    result = discovery.evaluate(unaffordable_shop_pair);
    assert(result.status == DirectionDiscoveryStatus::InsufficientEvidence);
    assert(result.hypotheses.empty());

    // One isolated unit is not enough, even if it is a 5-cost carry.
    DirectionDiscoveryInput isolated;
    isolated.units = {unit(30, {"Legend"}, 1, true, false, false, true, true, 5.0, 5)};
    result = discovery.evaluate(isolated);
    assert(result.status == DirectionDiscoveryStatus::InsufficientEvidence);
    assert(result.hypotheses.empty());

    // Empty shop / missing trait metadata does not create favorable evidence.
    DirectionDiscoveryInput no_shop;
    no_shop.units = {
        unit(40, {"Sentinel"}, 1, true),
        unit(41, {"Sentinel"}, 1, false, true)
    };
    result = discovery.evaluate(no_shop);
    assert(result.status == DirectionDiscoveryStatus::HypothesesFound);
    assert(result.hypotheses.front().shop_copies == 0);
    assert(!result.hypotheses.front().synergy_reachable ||
           result.hypotheses.front().synergy_owned_count >= 2);

    // Competing hypotheses are ranked; a small lead does not dislodge the
    // previous viable direction.
    DirectionDiscoveryInput competing;
    competing.previous_direction = "Bruiser";
    competing.maximum_hypotheses = 3;
    competing.units = {
        unit(50, {"Bruiser"}, 2, true, false, false, false, true, 2.0),
        unit(51, {"Bruiser"}, 1, false, true),
        unit(52, {"Invoker"}, 2, true, false, false, false, true, 5.0),
        unit(53, {"Invoker"}, 1, false, true)
    };
    result = discovery.evaluate(competing);
    assert(result.hypotheses.size() == 2);
    assert(result.hypotheses.front().anchor.direction == "Bruiser");

    // Cost is part of the opportunity-cost estimate, but expensive units
    // are not categorically excluded from early direction discovery.
    DirectionDiscoveryInput cost_aware;
    cost_aware.gold_available = 2;
    cost_aware.units = {
        unit(70, {"LowCost"}, 1, true, false, false, false, true, 1.0, 1),
        unit(71, {"LowCost"}, 1, false, true, false, false, false, 0.0, 1),
        unit(72, {"HighCost"}, 1, true, false, false, false, true, 1.0, 5),
        unit(73, {"HighCost"}, 1, false, true, false, false, false, 0.0, 5)
    };
    cost_aware.units[0].pool_remaining = 20;
    cost_aware.units[1].pool_remaining = 20;
    cost_aware.units[2].pool_remaining = 0;
    cost_aware.units[3].pool_remaining = 0;
    result = discovery.evaluate(cost_aware);
    assert(result.hypotheses.size() == 2);
    const auto low_cost = std::find_if(result.hypotheses.begin(),
        result.hypotheses.end(), [](const auto& h) {
            return h.anchor.direction == "LowCost";
        });
    const auto high_cost = std::find_if(result.hypotheses.begin(),
        result.hypotheses.end(), [](const auto& h) {
            return h.anchor.direction == "HighCost";
        });
    assert(low_cost != result.hypotheses.end());
    assert(high_cost != result.hypotheses.end());
    assert(low_cost->score > high_cost->score);
    assert(low_cost->score_explanation.find("cost_penalty=") != std::string::npos);
    assert(low_cost->score_explanation.find("star_progress=") != std::string::npos);
    assert(low_cost->score_explanation.find("pool_remaining=40") != std::string::npos);
    assert(high_cost->score_explanation.find("pool_remaining=0") != std::string::npos);

    // A defined composition suppresses free exploration entirely.
    competing.composition_defined = true;
    competing.active_composition_identity = "composition:active";
    result = discovery.evaluate(competing);
    assert(result.status == DirectionDiscoveryStatus::CompositionBound);
    assert(result.hypotheses.empty());

    // Duplicate champion rows are rejected: callers must aggregate copies.
    DirectionDiscoveryInput invalid;
    invalid.units = {unit(60, {"Duelist"}), unit(60, {"Duelist"})};
    result = discovery.evaluate(invalid);
    assert(result.status == DirectionDiscoveryStatus::InvalidInput);

    std::cout << "initial strategic direction discovery tests passed\n";
    return 0;
}
