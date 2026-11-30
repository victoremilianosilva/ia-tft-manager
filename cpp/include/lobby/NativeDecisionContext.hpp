#pragma once

#include "lobby/TftEngine.hpp"

#include <cstddef>
#include <cstdint>
#include <memory>
#include <map>
#include <unordered_set>
#include <stdexcept>
#include <string>

namespace tft {

// Explicit availability prevents a default numeric value from being confused
// with an observed zero. This status is metadata, never a policy feature.
enum class ContextAvailability : std::uint8_t {
    Complete,
    Partial,
    Empty,
    Unknown,
    Missing,
    Stale,
    Incompatible,
    NotApplicable
};

struct NativeTraitCount {
    std::string trait_id;
    std::uint32_t board_count{0};
    std::uint32_t bench_count{0};
    std::uint32_t board_bench_count{0};
    // AuditUnitSnapshot::trait_names is static catalog membership. The current
    // Engine does not publish item-granted trait ownership as a separate fact.
    ContextAvailability item_granted_availability{ContextAvailability::Unknown};
};

struct ContextProvenance {
    std::string producer;
    std::string source_namespace;
    std::uint32_t contract_version{0};
    std::uint64_t episode_id{0};
    std::uint64_t snapshot_sequence{0};
    std::uint64_t player_decision_sequence{0};
};

// Shared structural and identity validation for every native context wrapper.
// Keep this in one place so spatial and decision views cannot accept different
// snapshot generations or silently diverge on identity requirements.
inline void validate_native_context_snapshot(const AuditSnapshot& snapshot) {
    if (snapshot.contract_id != "tft.native-state-snapshot" ||
        snapshot.contract_version != 7 ||
        snapshot.temporal_contract_id != "tft.engine.temporal-history" ||
        snapshot.temporal_contract_version != 1 ||
        snapshot.temporal_events.size() > snapshot.temporal_retention_events) {
        throw std::invalid_argument("Unsupported native context snapshot contract");
    }
    if (snapshot.engine_instance_id.empty() || snapshot.snapshot_sequence == 0) {
        throw std::invalid_argument("Native context snapshot identity is incomplete");
    }
    if (snapshot.shared_pool.contract_id != "tft.shared-champion-pool-snapshot" ||
        snapshot.shared_pool.contract_version != 2) {
        throw std::invalid_argument("Native shared pool snapshot contract mismatch");
    }
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        if (snapshot.players[i].player_id != static_cast<std::int32_t>(i)) {
            throw std::invalid_argument("Native context player ordering mismatch");
        }
    }
}

// Immutable, owner-backed view over the exact AuditSnapshot captured with the
// observation/mask decision. It deliberately references the snapshot rather
// than copying lobby/player/item structures into a second schema.
class NativeDecisionContext final {
public:
    explicit NativeDecisionContext(
        std::shared_ptr<const AuditSnapshot> snapshot
    ) : snapshot_(std::move(snapshot)) {
        if (!snapshot_) {
            throw std::invalid_argument("NativeDecisionContext requires an owned snapshot");
        }
        validate_native_context_snapshot(*snapshot_);
    }

    const AuditSnapshot& snapshot() const noexcept { return *snapshot_; }
    std::shared_ptr<const AuditSnapshot> snapshot_owner() const noexcept { return snapshot_; }
    const AuditSharedPoolSnapshot& shared_pool() const noexcept {
        return snapshot_->shared_pool;
    }
    const AuditPlayerSnapshot& player(std::size_t index) const {
        if (index >= kPlayersPerLobby) {
            throw std::out_of_range("NativeDecisionContext player index out of range");
        }
        return snapshot_->players[index];
    }
    std::size_t player_count() const noexcept { return kPlayersPerLobby; }

    ContextProvenance provenance(std::size_t player_index) const {
        const auto& state = player(player_index);
        return ContextProvenance{
            snapshot_->producer,
            snapshot_->source_namespace,
            snapshot_->contract_version,
            snapshot_->episode_id,
            snapshot_->snapshot_sequence,
            snapshot_->player_decision_sequences[player_index]
        };
    }

    ContextAvailability availability() const noexcept {
        if (snapshot_->contract_id != "tft.native-state-snapshot" ||
            snapshot_->contract_version != 7 ||
            snapshot_->temporal_contract_id != "tft.engine.temporal-history" ||
            snapshot_->temporal_contract_version != 1 ||
            snapshot_->temporal_events.size() > snapshot_->temporal_retention_events ||
            snapshot_->engine_instance_id.empty() ||
            snapshot_->shared_pool.contract_id != "tft.shared-champion-pool-snapshot" ||
            snapshot_->shared_pool.contract_version != 2 ||
            snapshot_->shared_pool.catalog_fingerprint.size() != 64) {
            return ContextAvailability::Incompatible;
        }
        return ContextAvailability::Complete;
    }

    ContextAvailability temporal_history_availability() const noexcept {
        if (snapshot_->temporal_contract_id != "tft.engine.temporal-history" ||
            snapshot_->temporal_contract_version != 1 ||
            snapshot_->temporal_events.size() > snapshot_->temporal_retention_events) {
            return ContextAvailability::Incompatible;
        }
        if (!snapshot_->temporal_history_complete) return ContextAvailability::Partial;
        return snapshot_->temporal_events.empty()
            ? ContextAvailability::Empty
            : ContextAvailability::Complete;
    }

    const std::vector<TemporalEvent>& temporal_events() const noexcept {
        return snapshot_->temporal_events;
    }

    const AntiLoopHistorySnapshot& anti_loop_history(std::size_t player_index) const {
        return player(player_index).anti_loop_history;
    }

    ContextAvailability anti_loop_history_availability(std::size_t player_index) const {
        const auto& history = anti_loop_history(player_index);
        if (history.contract_id != "tft.engine.anti-loop-history" || history.contract_version != 1)
            return ContextAvailability::Incompatible;
        if (history.position_history_hashes.empty() && history.move_history.empty() &&
            history.blocked_moves.empty() && history.state_visit_hashes.empty())
            return ContextAvailability::Empty;
        return ContextAvailability::Complete;
    }

    const std::array<std::string, 2>& temporal_causal_anchor_ids(std::size_t player_index) const {
        (void)player(player_index);
        return snapshot_->temporal_causal_anchor_ids[player_index];
    }

    ContextAvailability player_sequence_availability(std::size_t player_index) const {
        (void)player(player_index);
        return snapshot_->player_decision_sequences[player_index] == 0
            ? ContextAvailability::Missing
            : ContextAvailability::Complete;
    }

    ContextAvailability strategic_availability(std::size_t player_index) const {
        const auto& state = player(player_index);
        const auto& strategic = state.strategic_state;
        if (strategic.player_id != state.player_id ||
            strategic.episode_id != snapshot_->episode_id ||
            strategic.player_decision_sequence != snapshot_->player_decision_sequences[player_index] ||
            strategic.round != snapshot_->round) {
            return ContextAvailability::Stale;
        }
        return strategic.planner_outputs_valid
            ? ContextAvailability::Complete
            : ContextAvailability::Unknown;
    }

    ContextAvailability item_inventory_availability(std::size_t player_index) const {
        const auto& state = player(player_index);
        if (state.item_ownership_retired) {
            return ContextAvailability::Incompatible;
        }
        if (state.item_component_catalog.empty()) {
            return ContextAvailability::Unknown;
        }
        if (state.item_components.empty() && state.item_inventory.empty() &&
            state.equipped_items.empty()) {
            return ContextAvailability::Empty;
        }
        return ContextAvailability::Complete;
    }

    ContextAvailability pending_anvil_availability(std::size_t player_index) const {
        const auto& state = player(player_index);
        if (!state.pending_anvil) {
            return state.pending_anvil_sequence == 0 &&
                state.pending_anvil_options.empty()
                ? ContextAvailability::NotApplicable
                : ContextAvailability::Incompatible;
        }
        if (state.pending_anvil_sequence == 0 || state.pending_anvil_options.empty()) {
            return ContextAvailability::Partial;
        }
        return ContextAvailability::Complete;
    }

    std::vector<NativeTraitCount> trait_counts(std::size_t player_index) const {
        const auto& state = player(player_index);
        struct Counts { std::uint32_t board{0}; std::uint32_t bench{0}; };
        std::map<std::string, Counts> counts;
        const auto accumulate = [&counts](
            const auto& slots, bool on_board
        ) {
            for (const auto& unit : slots) {
                if (!unit.occupied) continue;
                std::unordered_set<std::string> unique_traits;
                for (const auto& trait : unit.trait_names) {
                    if (trait.empty() || !unique_traits.insert(trait).second) continue;
                    auto& value = counts[trait];
                    if (on_board) ++value.board;
                    else ++value.bench;
                }
            }
        };
        accumulate(state.board, true);
        accumulate(state.bench, false);
        std::vector<NativeTraitCount> result;
        result.reserve(counts.size());
        for (const auto& [trait, value] : counts) {
            result.push_back(NativeTraitCount{
                trait, value.board, value.bench, value.board + value.bench,
                ContextAvailability::Unknown
            });
        }
        return result;
    }

private:
    std::shared_ptr<const AuditSnapshot> snapshot_;
};

} // namespace tft
