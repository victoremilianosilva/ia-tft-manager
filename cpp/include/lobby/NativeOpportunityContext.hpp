#pragma once

#include "lobby/TftEngine.hpp"

#include <cstddef>
#include <memory>
#include <stdexcept>
#include <utility>

namespace tft {

// Zero-copy, immutable view over the compact decision boundary already
// produced for PPO. It intentionally does not own an Engine clone, catalog,
// shared pool copy, temporal history, or AuditSnapshot.
class NativeOpportunityContext final {
public:
    NativeOpportunityContext(NativeDecisionStateOwner owner, std::size_t player_index)
        : owner_(std::move(owner)), player_index_(player_index) {
        if (!owner_) {
            throw std::invalid_argument("NativeOpportunityContext requires a decision owner");
        }
        if (player_index_ >= kPlayersPerLobby) {
            throw std::out_of_range("NativeOpportunityContext player index out of range");
        }

        const auto& projection = owner_->semantic_projection;
        if (projection.engine_instance_id.empty() ||
            projection.snapshot_sequence == 0 ||
            projection.player_decision_sequences[player_index_] == 0 ||
            projection.players[player_index_].player_id !=
                static_cast<std::int32_t>(player_index_)) {
            throw std::invalid_argument("Native opportunity decision identity is incomplete");
        }
    }

    const SemanticProjectionCarrier& projection() const noexcept {
        return owner_->semantic_projection;
    }

    const SemanticProjectionPlayerCarrier& player() const noexcept {
        return owner_->semantic_projection.players[player_index_];
    }

    const PlayerActionMasks& legal_actions() const noexcept {
        return owner_->action_masks[player_index_];
    }

    const std::string& engine_instance_id() const noexcept {
        return owner_->semantic_projection.engine_instance_id;
    }

    std::uint64_t episode_id() const noexcept {
        return owner_->semantic_projection.episode_id;
    }

    std::uint64_t snapshot_sequence() const noexcept {
        return owner_->semantic_projection.snapshot_sequence;
    }

    std::uint64_t player_decision_sequence() const noexcept {
        return owner_->semantic_projection.player_decision_sequences[player_index_];
    }

    std::uint32_t round() const noexcept {
        return owner_->semantic_projection.round;
    }

    std::uint32_t stage() const noexcept {
        return owner_->semantic_projection.stage;
    }

    // The owner is exposed as const shared ownership for downstream evidence
    // records to pin this exact decision without copying its payload.
    const NativeDecisionStateOwner& owner() const noexcept { return owner_; }

private:
    NativeDecisionStateOwner owner_;
    std::size_t player_index_{0};
};

} // namespace tft
