#pragma once

#include "decision/DecisionTypes.hpp"
#include "lobby/EconomyEngine.hpp"
#include "lobby/NativeOpportunityContext.hpp"

#include <algorithm>
#include <cstdint>
#include <optional>
#include <string>
#include <utility>
#include <vector>

namespace tft::strategy {

// A legal action proven by the exact immutable decision boundary. This is
// factual availability only: it deliberately carries no evaluator score or
// fabricated strategic/board value.
struct NativeLegalOpportunity final {
    PlayerAction action{};
    std::string candidate_id;
    std::string source{"native_action_masks+semantic_projection.v1"};
    std::uint64_t episode_id{0};
    std::uint64_t snapshot_sequence{0};
    std::uint64_t player_decision_sequence{0};
    std::uint64_t valid_through_player_decision_sequence{0};
    std::uint32_t round{0};
    std::uint32_t stage{0};
    std::optional<std::int32_t> direct_gold_cost;
    std::optional<std::int32_t> lost_interest_cost;
};

// Enumerates concrete legal action tuples from native masks and same-snapshot
// facts. No Engine clone, catalog lookup, evaluator output, RNG, or mutation.
// The caller chooses when to request this (not part of PPO inference hot path).
class NativeOpportunityEnumerator final {
public:
    [[nodiscard]] std::vector<NativeLegalOpportunity> enumerate(
        const NativeOpportunityContext& context) const {
        std::vector<NativeLegalOpportunity> out;
        const auto& masks = context.legal_actions();
        const auto& player = context.player();

        const auto enabled = [](std::uint8_t value) noexcept { return value == 1; };
        const auto type_enabled = [&](decision::ActionType type) noexcept {
            return enabled(masks.type_mask[static_cast<std::size_t>(type)]);
        };
        const auto append = [&](decision::ActionType type, std::int32_t a1,
                                std::int32_t a2, std::int32_t a3,
                                std::int32_t a4, std::int32_t a5,
                                std::optional<std::int32_t> gold_cost = std::nullopt) {
            NativeLegalOpportunity candidate;
            candidate.action.values = {
                static_cast<std::int32_t>(type), a1, a2, a3, a4, a5};
            candidate.episode_id = context.episode_id();
            candidate.snapshot_sequence = context.snapshot_sequence();
            candidate.player_decision_sequence = context.player_decision_sequence();
            // Evidence is valid only for this exact decision. Any subsequent
            // player decision expires it; it is never silently carried forward.
            candidate.valid_through_player_decision_sequence =
                context.player_decision_sequence();
            candidate.round = context.round();
            candidate.stage = context.stage();
            candidate.direct_gold_cost = gold_cost;
            if (gold_cost.has_value() && *gold_cost >= 0 &&
                *gold_cost <= player.gold) {
                const EconomyEngine economy;
                const auto interest_before = economy.get_interest(player.gold);
                const auto interest_after = economy.get_interest(player.gold - *gold_cost);
                candidate.lost_interest_cost =
                    std::max<std::int32_t>(0, interest_before - interest_after);
            }
            candidate.candidate_id =
                context.engine_instance_id() + ":" +
                std::to_string(candidate.episode_id) + ":" +
                std::to_string(candidate.player_decision_sequence) + ":" +
                std::to_string(candidate.action.values[0]) + ":" +
                std::to_string(a1) + ":" + std::to_string(a2) + ":" +
                std::to_string(a3) + ":" + std::to_string(a4) + ":" +
                std::to_string(a5);
            out.push_back(std::move(candidate));
        };

        // BUY requires both the type mask and a real occupied shop offer.
        // The mask alone may contain a categorical fallback in other heads.
        if (type_enabled(decision::ActionType::BUY)) {
            for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                const auto& offer = player.shop[slot];
                if (!enabled(masks.shop_mask[slot]) || !offer.occupied ||
                    offer.cost <= 0 || offer.cost > player.gold) continue;
                append(decision::ActionType::BUY, static_cast<std::int32_t>(slot),
                    0, 0, 0, 0, offer.cost);
            }
        }

        if (type_enabled(decision::ActionType::REROLL) &&
            player.gold >= EconomyEngine::REROLL_COST)
            append(decision::ActionType::REROLL, 0, 0, 0, 0, 0,
                EconomyEngine::REROLL_COST);

        if (type_enabled(decision::ActionType::BUY_XP) &&
            player.gold >= EconomyEngine::BUY_XP_COST)
            append(decision::ActionType::BUY_XP, 0, 0, 0, 0, 0,
                EconomyEngine::BUY_XP_COST);

        // SELL uses the bench-source mask; empty/fallback slots are rejected
        // using the same immutable bench facts.
        if (type_enabled(decision::ActionType::SELL)) {
            for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
                const auto& unit = player.bench[slot];
                if (!enabled(masks.bench_source_mask[slot]) || !unit.occupied ||
                    unit.uuid.empty()) continue;
                append(decision::ActionType::SELL, 0,
                    static_cast<std::int32_t>(slot), 0, 0, 0);
            }
        }

        // MOVE_BENCH uses the conditioned [bench source, board target] matrix.
        if (type_enabled(decision::ActionType::MOVE_BENCH)) {
            for (std::size_t source = 0; source < kBenchSlots; ++source) {
                const auto& unit = player.bench[source];
                if (unit.uuid.empty() || !unit.occupied) continue;
                for (std::size_t target = 0; target < kBoardSlots; ++target) {
                    const auto index = source * kBoardSlots + target;
                    if (!enabled(masks.bench_to_board_target_masks[index])) continue;
                    append(decision::ActionType::MOVE_BENCH, 0,
                        static_cast<std::int32_t>(source),
                        static_cast<std::int32_t>(target), 0, 0);
                }
            }
        }

        // MOVE_BOARD uses the conditioned [board source, board target] matrix.
        if (type_enabled(decision::ActionType::MOVE_BOARD)) {
            for (std::size_t source = 0; source < kBoardSlots; ++source) {
                const auto& unit = player.board[source];
                if (!unit.occupied || unit.uuid.empty()) continue;
                for (std::size_t target = 0; target < kBoardSlots; ++target) {
                    const auto index = source * kBoardSlots + target;
                    if (!enabled(masks.board_move_target_masks[index])) continue;
                    append(decision::ActionType::MOVE_BOARD, 0, 0, 0,
                        static_cast<std::int32_t>(source),
                        static_cast<std::int32_t>(target));
                }
            }
        }

        // PASS is the neutral observed baseline, not a sacrificed alternative.
        return out;
    }
};

} // namespace tft::strategy
