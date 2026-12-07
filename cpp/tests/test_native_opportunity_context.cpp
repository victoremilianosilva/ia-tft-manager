#include "lobby/NativeOpportunityContext.hpp"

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
    state->action_masks[3].type_mask[0] = 1;
    state->action_masks[3].shop_mask[2] = 1;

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
