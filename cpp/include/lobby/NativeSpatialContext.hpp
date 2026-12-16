#pragma once

#include "lobby/NativeDecisionContext.hpp"

#include <array>
#include <cstdint>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace tft {

enum class SpatialRelationKind : std::int32_t {
    RectangularNeighbor = 1,
    FrontlineSupportsBackline = 2
};

struct NativeSpatialRelation {
    std::int32_t source_slot{0};
    std::int32_t target_slot{0};
    SpatialRelationKind kind{SpatialRelationKind::RectangularNeighbor};
};

class NativeSpatialContext final {
public:
    explicit NativeSpatialContext(
        std::shared_ptr<const AuditSnapshot> snapshot,
        std::size_t player_index
    ) : snapshot_(std::move(snapshot)), player_index_(player_index) {
        if (!snapshot_) {
            throw std::invalid_argument("NativeSpatialContext requires an owned snapshot");
        }
        // Match NativeDecisionContext's contract and identity gate. A spatial
        // projection must never accept a snapshot that the decision context
        // would reject.
        validate_native_context_snapshot(*snapshot_);
        if (player_index_ >= kPlayersPerLobby) {
            throw std::out_of_range("spatial player index out of range");
        }
        build();
    }

    static constexpr const char* kContractId = "tft.native-spatial-context";
    static constexpr std::uint32_t kContractVersion = 1;
    static constexpr const char* kGeometryId = "tft.board-grid.rectangular-4x7";

    const std::string& geometry_id() const noexcept { return geometry_id_; }
    std::uint32_t geometry_version() const noexcept { return geometry_version_; }
    std::uint32_t rows() const noexcept { return rows_; }
    std::uint32_t columns() const noexcept { return columns_; }
    ContextAvailability availability() const noexcept { return availability_; }
    std::size_t player_index() const noexcept { return player_index_; }
    const std::string& engine_instance_id() const noexcept { return snapshot_->engine_instance_id; }
    std::uint64_t episode_id() const noexcept { return snapshot_->episode_id; }
    std::uint64_t snapshot_sequence() const noexcept { return snapshot_->snapshot_sequence; }
    std::uint64_t player_decision_sequence() const noexcept {
        return snapshot_->player_decision_sequences[player_index_];
    }
    const std::array<std::int32_t, kBoardSlots>& row_buffer() const noexcept { return rows_buffer_; }
    const std::array<std::int32_t, kBoardSlots>& column_buffer() const noexcept { return columns_buffer_; }
    const std::array<std::uint8_t, kBoardSlots>& occupancy_buffer() const noexcept { return occupancy_buffer_; }
    const std::array<std::int32_t, kBoardSlots>& catalog_id_buffer() const noexcept { return catalog_id_buffer_; }
    const std::array<std::int32_t, kBoardSlots>& role_buffer() const noexcept { return role_buffer_; }
    const std::array<std::array<float, 5>, kBoardSlots>& stats_buffer() const noexcept { return stats_buffer_; }
    const std::array<double, kBoardSlots>& attack_range_buffer() const noexcept { return attack_range_buffer_; }
    const std::vector<NativeSpatialRelation>& relations() const noexcept { return relations_; }
    const std::int32_t* empty_relations_data() const noexcept {
        return &empty_relations_sentinel_;
    }
    const AuditPlayerSnapshot& metrics() const noexcept { return snapshot_->players[player_index_]; }

private:
    static bool frontline(std::int32_t role) noexcept { return role == 0 || role == 3; }
    static bool backline(std::int32_t role) noexcept { return role == 1 || role == 2; }

    void build() {
        geometry_id_ = snapshot_->board_geometry_id;
        geometry_version_ = snapshot_->board_geometry_version;
        rows_ = snapshot_->board_rows;
        columns_ = snapshot_->board_columns;
        if (geometry_id_ != kGeometryId || geometry_version_ != 1 ||
            rows_ != 4 || columns_ != 7) {
            availability_ = ContextAvailability::Incompatible;
            return;
        }

        const auto& board = snapshot_->players[player_index_].board;
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            const auto& unit = board[slot];
            rows_buffer_[slot] = static_cast<std::int32_t>(slot / columns_);
            columns_buffer_[slot] = static_cast<std::int32_t>(slot % columns_);
            occupancy_buffer_[slot] = unit.occupied ? 1 : 0;
            catalog_id_buffer_[slot] = unit.champion_internal_id;
            role_buffer_[slot] = unit.occupied ? unit.role : -1;
            attack_range_buffer_[slot] = unit.attack_range;
            stats_buffer_[slot] = {
                static_cast<float>(unit.attack_damage),
                static_cast<float>(unit.attack_speed),
                static_cast<float>(unit.max_health),
                static_cast<float>(unit.armor),
                static_cast<float>(unit.magic_resist)
            };
        }

        // At most 112 undirected 8-neighbor edges, with one optional directed
        // support relation per edge. Reserve once and avoid string-buffer
        // projections: identity checks read directly from the immutable board.
        relations_.reserve(kBoardSlots * 8);
        constexpr int directions[8][2] = {
            {-1, -1}, {-1, 0}, {-1, 1}, {0, -1},
            {0, 1}, {1, -1}, {1, 0}, {1, 1}
        };
        for (std::size_t source = 0; source < kBoardSlots; ++source) {
            if (!occupancy_buffer_[source] || board[source].uuid.empty()) {
                continue;
            }
            for (const auto& direction : directions) {
                const int row = rows_buffer_[source] + direction[0];
                const int column = columns_buffer_[source] + direction[1];
                if (row < 0 || row >= 4 || column < 0 || column >= 7) {
                    continue;
                }
                const auto target = static_cast<std::size_t>(row * 7 + column);
                if (target <= source || !occupancy_buffer_[target] ||
                    board[target].uuid.empty()) {
                    continue;
                }

                relations_.push_back({
                    static_cast<std::int32_t>(source),
                    static_cast<std::int32_t>(target),
                    SpatialRelationKind::RectangularNeighbor
                });
                if (frontline(role_buffer_[source]) &&
                    backline(role_buffer_[target]) &&
                    rows_buffer_[source] < rows_buffer_[target]) {
                    relations_.push_back({
                        static_cast<std::int32_t>(source),
                        static_cast<std::int32_t>(target),
                        SpatialRelationKind::FrontlineSupportsBackline
                    });
                } else if (frontline(role_buffer_[target]) &&
                           backline(role_buffer_[source]) &&
                           rows_buffer_[target] < rows_buffer_[source]) {
                    relations_.push_back({
                        static_cast<std::int32_t>(target),
                        static_cast<std::int32_t>(source),
                        SpatialRelationKind::FrontlineSupportsBackline
                    });
                }
            }
        }
        availability_ = ContextAvailability::Complete;
    }

    std::shared_ptr<const AuditSnapshot> snapshot_;
    std::size_t player_index_{0};
    std::string geometry_id_;
    std::uint32_t geometry_version_{0};
    std::uint32_t rows_{0};
    std::uint32_t columns_{0};
    ContextAvailability availability_{ContextAvailability::Unknown};
    std::array<std::int32_t, kBoardSlots> rows_buffer_{};
    std::array<std::int32_t, kBoardSlots> columns_buffer_{};
    std::array<std::int32_t, kBoardSlots> catalog_id_buffer_{};
    std::array<std::int32_t, kBoardSlots> role_buffer_{};
    std::array<std::uint8_t, kBoardSlots> occupancy_buffer_{};
    std::array<std::array<float, 5>, kBoardSlots> stats_buffer_{};
    std::array<double, kBoardSlots> attack_range_buffer_{};
    std::vector<NativeSpatialRelation> relations_;
    // Non-null, context-owned storage lets empty NumPy views retain this owner.
    std::int32_t empty_relations_sentinel_{0};
};

} // namespace tft
