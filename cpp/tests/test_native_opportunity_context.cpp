#include "lobby/NativeOpportunityContext.hpp"
#include "strategy/NativeOpportunityEnumerator.hpp"

#include <cassert>
#include <memory>
#include <stdexcept>

int main() {
    auto state = std::make_shared<tft::NativeDecisionState>();
    auto& projection = state->semantic_projection;
    projection.engine_instance_id = "engine-opportunity-test";
    projection.episode_id = 17;
    projection.snapshot_sequence = 23;
    projection.player_decision_sequences[3] = 29;
    projection.round = 8;
    projection.stage = 2;
    projection.players[3].player_id = 3;
    projection.players[3].gold = 42;

    auto& masks = state->action_masks[3];
    masks.type_mask[0] = 1; // BUY
    masks.type_mask[1] = 1; // REROLL
    masks.type_mask[2] = 1; // BUY_XP
    masks.type_mask[3] = 1; // MOVE_BENCH
    masks.type_mask[4] = 1; // MOVE_BOARD
    masks.type_mask[5] = 1; // SELL
    masks.shop_mask[2] = 1;
    masks.shop_mask[3] = 1; // Must not create a candidate without an offer.
    masks.bench_source_mask[1] = 1;
    masks.bench_to_board_target_masks[1 * tft::kBoardSlots + 4] = 1;
    masks.board_move_target_masks[2 * tft::kBoardSlots + 3] = 1;
    masks.board_source_mask[2] = 1;

    auto& player = projection.players[3];
    player.shop[2].occupied = true;
    player.shop[2].cost = 3;
    player.bench[1].occupied = true;
    player.bench[1].uuid = "bench-unit-1";
    player.board[2].occupied = true;
    player.board[2].uuid = "board-unit-2";

    // PPO-path context is valid without allocating the expensive AuditSnapshot.
    assert(!state->audit_snapshot);
    tft::NativeDecisionStateOwner owner = state;
    tft::NativeOpportunityContext context(owner, 3);
    owner.reset();
    state.reset();

    assert(context.engine_instance_id() == "engine-opportunity-test");
    assert(context.episode_id() == 17);
    assert(context.snapshot_sequence() == 23);
    assert(context.player_decision_sequence() == 29);
    assert(context.round() == 8);
    assert(context.stage() == 2);
    assert(context.player().gold == 42);
    assert(context.legal_actions().type_mask[0] == 1);
    assert(context.legal_actions().shop_mask[2] == 1);
    assert(context.owner() != nullptr);
    assert(!context.owner()->audit_snapshot);

    const auto alternatives =
        tft::strategy::NativeOpportunityEnumerator{}.enumerate(context);
    assert(alternatives.size() == 6);
    bool found_buy = false;
    bool found_reroll = false;
    bool found_xp = false;
    bool found_sell = false;
    bool found_bench_move = false;
    bool found_board_move = false;
    for (const auto& alternative : alternatives) {
        assert(alternative.episode_id == 17);
        assert(alternative.snapshot_sequence == 23);
        assert(alternative.player_decision_sequence == 29);
        assert(alternative.valid_through_player_decision_sequence == 29);
        assert(alternative.round == 8);
        assert(alternative.stage == 2);
        assert(!alternative.candidate_id.empty());
        assert(alternative.source == "native_action_masks+semantic_projection.v1");
        assert(alternative.action.values[0] !=
            static_cast<int>(tft::decision::ActionType::PASS));
        const auto type = alternative.action.values[0];
        if (type == static_cast<int>(tft::decision::ActionType::BUY)) {
            found_buy = alternative.action.values[1] == 2;
            assert(alternative.direct_gold_cost == 3);
            assert(alternative.lost_interest_cost == 1);
        } else if (type == static_cast<int>(tft::decision::ActionType::REROLL)) {
            found_reroll = true;
            assert(alternative.direct_gold_cost == 2);
            assert(alternative.lost_interest_cost == 0);
        } else if (type == static_cast<int>(tft::decision::ActionType::BUY_XP)) {
            found_xp = true;
            assert(alternative.direct_gold_cost == 4);
            assert(alternative.lost_interest_cost == 1);
        } else if (type == static_cast<int>(tft::decision::ActionType::SELL)) {
            found_sell = alternative.action.values[2] == 1;
        } else if (type == static_cast<int>(tft::decision::ActionType::MOVE_BENCH)) {
            found_bench_move = alternative.action.values[2] == 1 &&
                alternative.action.values[3] == 4;
        } else if (type == static_cast<int>(tft::decision::ActionType::MOVE_BOARD)) {
            found_board_move = alternative.action.values[4] == 2 &&
                alternative.action.values[5] == 3;
        }
    }
    assert(found_buy && found_reroll && found_xp && found_sell &&
        found_bench_move && found_board_move);

    bool rejected_player = false;
    try {
        tft::NativeOpportunityContext invalid(context.owner(), tft::kPlayersPerLobby);
    } catch (const std::out_of_range&) {
        rejected_player = true;
    }
    assert(rejected_player);

    bool rejected_identity = false;
    try {
        auto incomplete = std::make_shared<tft::NativeDecisionState>();
        incomplete->semantic_projection.players[0].player_id = 0;
        tft::NativeOpportunityContext invalid(incomplete, 0);
    } catch (const std::invalid_argument&) {
        rejected_identity = true;
    }
    assert(rejected_identity);
    return 0;
}
