
#include <algorithm>
#include <exception>
#include <thread>
#include <array>
#include <cstdint>
#include <cstddef>
#include <memory>
#include <limits>
#include <optional>
#include <stdexcept>
#include <string>
#include <utility>
#include <unordered_map>
#include <unordered_set>
#include <vector>

#include <pybind11/numpy.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include "lobby/TftEngine.hpp"
#include "lobby/NativeWorkerPool.hpp"
#include "lobby/SemanticProjectionV9.hpp"
#include "lobby/NativeDecisionContext.hpp"
#include "lobby/NativeSpatialContext.hpp"
#include "strategy/PositioningEngine.hpp"
#include "reward/RewardManager.hpp"
#include "combat/CombatProfileEngine.hpp"
#include "strategy/SynergyEngine.hpp"
#include "strategy/StrategicPlanning.hpp"

namespace py = pybind11;

namespace {

using tft::PlayerActionMasks;
using tft::TFTEngine;

template <std::size_t N>
py::array_t<float> readonly_float_view(
    const std::array<float, N>& source,
    py::handle owner
) {
    py::array_t<float> view(
        {static_cast<py::ssize_t>(N)},
        {static_cast<py::ssize_t>(sizeof(float))},
        source.data(),
        owner
    );
    view.attr("setflags")(false);
    return view;
}

template <std::size_t Rows, std::size_t Cols>
py::array_t<float> readonly_float_view(
    const std::array<std::array<float, Cols>, Rows>& source,
    py::handle owner
) {
    py::array_t<float> view(
        {static_cast<py::ssize_t>(Rows), static_cast<py::ssize_t>(Cols)},
        {static_cast<py::ssize_t>(Cols * sizeof(float)),
         static_cast<py::ssize_t>(sizeof(float))},
        source.front().data(),
        owner
    );
    view.attr("setflags")(false);
    return view;
}

template <std::size_t N>
py::array_t<bool> mask_1d(
    const std::array<std::uint8_t, N>& source
) {
    py::array_t<bool> result(static_cast<py::ssize_t>(N));
    auto out = result.mutable_unchecked<1>();
    for (std::size_t i = 0; i < N; ++i) {
        out(static_cast<py::ssize_t>(i)) = source[i] != 0;
    }
    return result;
}

template <std::size_t Rows, std::size_t Cols>
py::array_t<bool> mask_2d(
    const std::array<std::uint8_t, Rows * Cols>& source
) {
    py::array_t<bool> result({
        static_cast<py::ssize_t>(Rows),
        static_cast<py::ssize_t>(Cols)
    });
    auto out = result.mutable_unchecked<2>();
    for (std::size_t row = 0; row < Rows; ++row) {
        for (std::size_t col = 0; col < Cols; ++col) {
            out(static_cast<py::ssize_t>(row), static_cast<py::ssize_t>(col)) =
                source[row * Cols + col] != 0;
        }
    }
    return result;
}

// Snapshot serialization still needs its structured per-player mask mapping.
py::dict masks_to_dict(const PlayerActionMasks& masks) {
    py::dict result;
    result["type_mask"] = mask_1d(masks.type_mask);
    result["shop_mask"] = mask_1d(masks.shop_mask);
    result["bench_source_mask"] = mask_1d(masks.bench_source_mask);
    result["board_target_mask"] = mask_1d(masks.board_target_mask);
    result["board_source_mask"] = mask_1d(masks.board_source_mask);
    result["board_move_target_masks"] = mask_2d<28, 28>(masks.board_move_target_masks);
    result["bench_move_source_mask"] = mask_1d(masks.bench_move_source_mask);
    result["bench_to_board_target_masks"] = mask_2d<9, 28>(masks.bench_to_board_target_masks);
    result["item_inventory_mask"] = mask_1d(masks.item_inventory_mask);
    result["item_component_first_mask"] = mask_1d(masks.item_component_first_mask);
    result["item_component_pair_masks"] = mask_2d<10, 10>(masks.item_component_pair_masks);
    result["item_target_mask"] = mask_1d(masks.item_target_mask);
    return result;
}

// Preserve the structured public getter used by diagnostics and legacy callers.
py::list masks_to_list(
    const std::array<PlayerActionMasks, 8>& masks
) {
    py::list result;
    for (const auto& player_masks : masks) {
        result.append(masks_to_dict(player_masks));
    }
    return result;
}

// Stable packed layout shared with CppTFTLobbyWrapper._copy_action_masks.
// The field order matches action_contract.MASK_SHAPES exactly.
constexpr std::size_t kPackedActionMaskWidth =
    9 + 5 + 9 + 28 + 28 + (28 * 28) + 9 + (9 * 28) + 9 + 10 + (10 * 10) + 37;

template <std::size_t N>
void append_packed_mask(
    bool* destination,
    std::size_t& offset,
    const std::array<std::uint8_t, N>& source
) {
    for (const auto value : source) {
        destination[offset++] = value != 0;
    }
}

py::array_t<bool> masks_to_packed_array(
    const std::array<PlayerActionMasks, 8>& masks
) {
    py::array_t<bool> result({
        static_cast<py::ssize_t>(8),
        static_cast<py::ssize_t>(kPackedActionMaskWidth)
    });
    auto* destination = result.mutable_data();

    for (std::size_t player = 0; player < masks.size(); ++player) {
        std::size_t offset = player * kPackedActionMaskWidth;
        const auto& source = masks[player];
        bool* row = destination + offset;
        offset = 0;
        append_packed_mask(row, offset, source.type_mask);
        append_packed_mask(row, offset, source.shop_mask);
        append_packed_mask(row, offset, source.bench_source_mask);
        append_packed_mask(row, offset, source.board_target_mask);
        append_packed_mask(row, offset, source.board_source_mask);
        append_packed_mask(row, offset, source.board_move_target_masks);
        append_packed_mask(row, offset, source.bench_move_source_mask);
        append_packed_mask(row, offset, source.bench_to_board_target_masks);
        append_packed_mask(row, offset, source.item_inventory_mask);
        append_packed_mask(row, offset, source.item_component_first_mask);
        append_packed_mask(row, offset, source.item_component_pair_masks);
        append_packed_mask(row, offset, source.item_target_mask);
        if (offset != kPackedActionMaskWidth) {
            throw std::runtime_error("Layout compactado de action masks inconsistente.");
        }
    }

    return result;
}

py::array_t<float> observations_to_array(
    const std::vector<float>& values,
    std::size_t observation_dim
) {
    const std::size_t expected =
        tft::kPlayersPerLobby * observation_dim;

    if (values.size() != expected) {
        throw std::runtime_error(
            "Quantidade de observacoes inconsistente."
        );
    }

    py::array_t<float> result({
        static_cast<py::ssize_t>(tft::kPlayersPerLobby),
        static_cast<py::ssize_t>(observation_dim)
    });

    std::copy(
        values.begin(),
        values.end(),
        result.mutable_data()
    );

    return result;
}


py::dict player_info_to_dict(const tft::PlayerInfo& player) {
    py::dict result;

    result["player_id"] = player.player_id;
    result["hp"] = player.hp;
    result["gold"] = player.gold;
    result["level"] = player.level;
    result["xp"] = player.xp;

    result["alive"] = player.alive;
    result["eliminated"] = player.eliminated;

    result["wins"] = player.wins;
    result["losses"] = player.losses;

    result["placement"] = player.placement.has_value()
        ? py::cast(*player.placement)
        : py::none();

    result["opponent_id"] = player.opponent_id.has_value()
        ? py::cast(*player.opponent_id)
        : py::none();
    result["matchup_id"] = player.matchup_id;
    result["matchup_side"] = player.matchup_side;
    result["board_transform_id"] = player.board_transform_id;
    result["matchup_round"] = player.matchup_round;
    result["matchup_sequence"] = player.matchup_sequence;

    result["damage_taken"] = player.damage_taken;
    result["board_quality_score"] = player.board_quality_score;
    result["board_positional_score"] = player.board_positional_score;
    result["board_structural_score"] = player.board_structural_score;
    result["board_quality_delta"] = player.board_quality_delta;
    result["board_exposed_carries"] = player.board_exposed_carries;
    result["board_frontline_count"] = player.board_frontline_count;
    result["board_isolated_frontline_count"] =
        player.board_isolated_frontline_count;
    result["board_important_bench_units_unplayed"] =
        player.board_important_bench_units_unplayed;

    return result;
}


template <typename Players>
py::list player_info_to_list(const Players& players) {
    py::list result;

    for (const auto& player : players) {
        result.append(player_info_to_dict(player));
    }

    return result;
}

py::dict audit_player_snapshot_to_dict(
    const tft::AuditPlayerSnapshot& player,
    bool include_masks = true,
    py::object item_view_owner = py::none()
) {
    const auto unit_to_dict = [](const tft::AuditUnitSnapshot& unit) {
        py::dict d;
        d["occupied"] = unit.occupied;
        d["champion_internal_id"] = unit.champion_internal_id;
        d["champion_id"] = unit.champion_id;
        d["uuid"] = unit.uuid;
        d["star"] = unit.star;
        d["cost"] = unit.cost;
        d["items"] = unit.item_ids;
        d["trait_names"] = unit.trait_names;
        d["role"] = unit.role;
        d["attack_damage"] = unit.attack_damage;
        d["attack_speed"] = unit.attack_speed;
        d["attack_range"] = unit.attack_range;
        d["max_health"] = unit.max_health;
        d["armor"] = unit.armor;
        d["magic_resist"] = unit.magic_resist;
        return d;
    };
    py::dict p;
        p["player_id"] = player.player_id;
        const auto& strategic = player.strategic_state;
        py::dict strategic_state;
        strategic_state["contract_id"] = strategic.contract_id;
        strategic_state["contract_version"] = strategic.contract_version;
        strategic_state["source_namespace"] = strategic.source_namespace;
        strategic_state["producer"] = strategic.producer;
        strategic_state["episode_id"] = strategic.episode_id;
        strategic_state["player_decision_sequence"] = strategic.player_decision_sequence;
        strategic_state["strategic_context_sequence"] = strategic.strategic_context_sequence;
        strategic_state["player_id"] = strategic.player_id;
        strategic_state["round"] = strategic.round;
        strategic_state["active_composition_valid"] = strategic.active_composition_valid;
        strategic_state["active_composition_id"] = strategic.active_composition_id;
        strategic_state["active_composition_version"] = strategic.active_composition_version;
        strategic_state["composition_candidate_set"] =
            strategic.composition_candidate_set_json.empty()
                ? py::none()
                : py::module_::import("json").attr("loads")(
                    strategic.composition_candidate_set_json);
        strategic_state["composition_target_level_valid"] = strategic.composition_target_level_valid;
        strategic_state["composition_target_level_evidence_current"] =
            strategic.composition_target_level_evidence_current;
        strategic_state["composition_target_level_composition_id"] =
            strategic.composition_target_level_composition_id;
        strategic_state["composition_target_level"] = strategic.composition_target_level;
        strategic_state["composition_target_level_previous"] = strategic.composition_target_level_previous;
        strategic_state["composition_target_level_revision_reason"] =
            strategic.composition_target_level_revision_reason;
        strategic_state["composition_target_level_plan_version"] = strategic.composition_target_level_plan_version;
        strategic_state["composition_target_level_composition_version"] = strategic.composition_target_level_composition_version;
        strategic_state["composition_target_level_selected_round"] = strategic.composition_target_level_selected_round;
        strategic_state["composition_target_level_reason"] = strategic.composition_target_level_reason;
        strategic_state["composition_target_level_provenance"] =
            strategic.composition_target_level_provenance;
        py::dict composition_target_level_evidence;
        const auto& target_level_evidence = strategic.composition_target_level_evidence;
        composition_target_level_evidence["available_mask"] = target_level_evidence.available_mask;
        composition_target_level_evidence["round"] = target_level_evidence.round;
        composition_target_level_evidence["stage"] = target_level_evidence.stage;
        composition_target_level_evidence["current_level"] = target_level_evidence.current_level;
        composition_target_level_evidence["gold"] = target_level_evidence.gold;
        composition_target_level_evidence["hp"] = target_level_evidence.hp;
        composition_target_level_evidence["board_strength"] = target_level_evidence.board_strength;
        composition_target_level_evidence["main_carry_cost"] = target_level_evidence.main_carry_cost;
        composition_target_level_evidence["main_carry_available"] = target_level_evidence.main_carry_available;
        composition_target_level_evidence["available_target_units"] = target_level_evidence.available_target_units;
        composition_target_level_evidence["target_unit_count"] = target_level_evidence.target_unit_count;
        composition_target_level_evidence["target_unit_cost_total"] = target_level_evidence.target_unit_cost_total;
        strategic_state["composition_target_level_evidence"] = composition_target_level_evidence;
        strategic_state["active_source_sequence"] = strategic.active_source_sequence;
        strategic_state["active_unit_ids"] = strategic.active_unit_ids;
        strategic_state["active_core_unit_ids"] = strategic.active_core_unit_ids;
        strategic_state["direction_valid"] = strategic.direction_valid;
        strategic_state["direction_identity"] = strategic.direction_identity;
        strategic_state["direction_selected_round"] = strategic.direction_selected_round;
        strategic_state["direction_reference_unit_ids"] = strategic.direction_reference_unit_ids;
        strategic_state["pivot_candidate_valid"] = strategic.pivot_candidate_valid;
        strategic_state["pivot_candidate_identity"] = strategic.pivot_candidate_identity;
        strategic_state["pivot_target_composition_identity"] = strategic.pivot_target_composition_identity;
        strategic_state["pivot_source_composition_version"] = strategic.pivot_source_composition_version;
        strategic_state["pivot_reference_unit_ids"] = strategic.pivot_reference_unit_ids;
        py::list unit_copy_progress;
        for (const auto& progress : strategic.unit_copy_progress) {
            py::dict row;
            row["champion_internal_id"] = progress.champion_internal_id;
            row["owned_copy_equivalent"] = progress.owned_copy_equivalent;
            row["copies_toward_next_star"] = progress.copies_toward_next_star;
            row["highest_star"] = progress.highest_star;
            unit_copy_progress.append(std::move(row));
        }
        strategic_state["unit_copy_progress"] = std::move(unit_copy_progress);
        strategic_state["opportunity_cost_available"] = strategic.opportunity_cost_available;
        strategic_state["planner_outputs_valid"] = strategic.planner_outputs_valid;
        strategic_state["planner_output_sequence"] = strategic.planner_output_sequence;
        py::list unit_priorities;
        for (const auto& priority : strategic.unit_priorities) {
            py::dict row;
            row["champion_internal_id"] = priority.champion_internal_id;
            row["intent"] = priority.intent;
            row["relation"] = priority.relation;
            row["priority"] = priority.priority;
            row["target_star"] = priority.target_star;
            row["sale_restricted"] = priority.sale_restricted;
            row["confidence"] = priority.confidence;
            unit_priorities.append(std::move(row));
        }
        strategic_state["unit_priorities"] = std::move(unit_priorities);
        py::list opportunity_costs;
        for (const auto& opportunity : strategic.opportunity_costs) {
            py::dict row;
            row["champion_internal_id"] = opportunity.champion_internal_id;
            row["value"] = opportunity.value;
            row["uncertainty"] = opportunity.uncertainty;
            row["horizon_rounds"] = opportunity.horizon_rounds;
            row["source"] = opportunity.source;
            row["forgone_candidate_id"] = opportunity.forgone_candidate_id;
            row["value_basis"] = opportunity.value_basis;
            opportunity_costs.append(std::move(row));
        }
        strategic_state["opportunity_costs"] = std::move(opportunity_costs);
        strategic_state["lineup_selected_unit_ids"] = strategic.lineup_selected_unit_ids;
        strategic_state["lineup_entry_unit_ids"] = strategic.lineup_entry_unit_ids;
        strategic_state["lineup_exit_unit_ids"] = strategic.lineup_exit_unit_ids;
        strategic_state["lineup_deferred_unit_ids"] = strategic.lineup_deferred_unit_ids;
        strategic_state["strategic_refresh_failed"] = strategic.strategic_refresh_failed;
        strategic_state["strategic_refresh_failure_reason"] =
            strategic.strategic_refresh_failure_reason;
        p["strategic_state"] = std::move(strategic_state);
        p["hp"] = player.hp;
        p["damage_taken"] = player.damage_taken;
        p["alive"] = player.alive;
        p["wins"] = player.wins;
        p["losses"] = player.losses;
        if (player.placement.has_value()) p["placement"] = *player.placement;
        else p["placement"] = py::none();
        if (player.opponent_id.has_value()) p["opponent_id"] = *player.opponent_id;
        else p["opponent_id"] = py::none();
        p["matchup_id"] = player.matchup_id;
        p["matchup_side"] = player.matchup_side;
        p["board_transform_id"] = player.board_transform_id;
        p["matchup_round"] = player.matchup_round;
        p["matchup_sequence"] = player.matchup_sequence;
        p["gold"] = player.gold;
        p["level"] = player.level;
        p["xp"] = player.xp;
        p["win_streak"] = player.win_streak;
        p["loss_streak"] = player.loss_streak;
        p["gold_before_interest"] = player.gold_before_interest;
        p["interest_if_resolved_now"] = player.interest_if_resolved_now;
        p["board_power"] = player.board_power;
        p["synergy_score"] = player.synergy_score;
        p["positioning_score"] = player.positioning_score;
        p["board_quality_score"] = player.board_quality_score;
        p["board_positional_score"] = player.board_positional_score;
        p["board_structural_score"] = player.board_structural_score;
        p["board_quality_delta"] = player.board_quality_delta;
        p["board_exposed_carries"] = player.board_exposed_carries;
        p["board_frontline_count"] = player.board_frontline_count;
        p["board_isolated_frontline_count"] = player.board_isolated_frontline_count;
        p["board_important_bench_units_unplayed"] = player.board_important_bench_units_unplayed;
        p["board_frontline_lane_count"] = player.board_frontline_lane_count;
        p["board_exposed_main_carries"] = player.board_exposed_main_carries;
        p["board_fragile_frontline_count"] = player.board_fragile_frontline_count;
        p["board_missing_frontline_count"] = player.board_missing_frontline_count;
        p["board_missing_backline_count"] = player.board_missing_backline_count;
        p["board_active_trait_count"] = player.board_active_trait_count;
        p["board_strategic_fit_score"] = player.board_strategic_fit_score;
        p["board_unit_quality_score"] = player.board_unit_quality_score;
        p["board_trait_coherence_score"] = player.board_trait_coherence_score;
        p["round_gold"] = player.round_gold;
        p["round_base_gold"] = player.round_base_gold;
        p["round_interest"] = player.round_interest;
        p["round_streak_gold"] = player.round_streak_gold;
        p["round_win_gold"] = player.round_win_gold;
        py::list board, bench, shop;
        for (const auto& unit : player.board) board.append(unit_to_dict(unit));
        for (const auto& unit : player.bench) bench.append(unit_to_dict(unit));
        for (const auto& unit : player.shop) shop.append(unit_to_dict(unit));
        p["board"] = board;
        p["bench"] = bench;
        p["shop"] = shop;
        p["shop_offer_revisions"] = player.shop_offer_revisions;
        p["item_components"] = player.item_components;
        p["item_inventory"] = player.item_inventory;
        py::list component_counts, inventory_counts, equipped_items;
        for (const auto& count : player.item_component_counts) { py::dict row; row["catalog_id"] = count.catalog_id; row["count"] = count.count; component_counts.append(std::move(row)); }
        for (const auto& count : player.item_inventory_counts) { py::dict row; row["catalog_id"] = count.catalog_id; row["count"] = count.count; inventory_counts.append(std::move(row)); }
        for (const auto& equipped : player.equipped_items) { py::dict row; row["unit_uuid"] = equipped.unit_uuid; row["location"] = equipped.location; row["slot"] = equipped.slot; row["catalog_id"] = equipped.catalog_id; equipped_items.append(std::move(row)); }
        p["item_component_counts"] = std::move(component_counts);
        p["item_inventory_counts"] = std::move(inventory_counts);
        p["equipped_items"] = std::move(equipped_items);
        p["item_ownership_retired"] = player.item_ownership_retired;
        py::list retired_component_counts, retired_inventory_counts, retired_equipped_counts, retired_anvils;
        for (const auto& count : player.retired_item_component_counts) { py::dict row; row["catalog_id"] = count.catalog_id; row["count"] = count.count; retired_component_counts.append(std::move(row)); }
        for (const auto& count : player.retired_item_inventory_counts) { py::dict row; row["catalog_id"] = count.catalog_id; row["count"] = count.count; retired_inventory_counts.append(std::move(row)); }
        for (const auto& equipped : player.retired_equipped_item_counts) { py::dict row; row["unit_uuid"] = equipped.unit_uuid; row["catalog_id"] = equipped.catalog_id; row["count"] = equipped.count; retired_equipped_counts.append(std::move(row)); }
        for (const auto& anvil : player.retired_pending_anvils) { py::dict row; row["sequence"] = anvil.sequence; row["kind"] = anvil.kind; row["options"] = anvil.options; retired_anvils.append(std::move(row)); }
        p["retired_item_component_counts"] = std::move(retired_component_counts);
        p["retired_item_inventory_counts"] = std::move(retired_inventory_counts);
        p["retired_equipped_item_counts"] = std::move(retired_equipped_counts);
        p["retired_pending_anvils"] = std::move(retired_anvils);
        p["item_component_catalog"] = player.item_component_catalog;
        p["pending_anvil"] = player.pending_anvil;
        p["pending_anvil_sequence"] = player.pending_anvil_sequence;
        p["pending_anvil_kind"] = player.pending_anvil_kind;
        p["pending_anvil_options"] = player.pending_anvil_options;
        if (item_view_owner.is_none()) {
            p["item_component_features"] = player.item_component_features;
            p["item_inventory_features"] = player.item_inventory_features;
            p["item_recipe_features"] = player.item_recipe_features;
            p["item_inventory_target_fit"] = player.item_inventory_target_fit;
            p["item_recipe_target_fit"] = player.item_recipe_target_fit;
            p["pending_anvil_option_features"] = player.pending_anvil_option_features;
        } else {
            p["item_component_features"] =
                readonly_float_view(player.item_component_features, item_view_owner);
            p["item_inventory_features"] =
                readonly_float_view(player.item_inventory_features, item_view_owner);
            p["item_recipe_features"] =
                readonly_float_view(player.item_recipe_features, item_view_owner);
            p["item_inventory_target_fit"] =
                readonly_float_view(player.item_inventory_target_fit, item_view_owner);
            p["item_recipe_target_fit"] =
                readonly_float_view(player.item_recipe_target_fit, item_view_owner);
            p["pending_anvil_option_features"] =
                readonly_float_view(player.pending_anvil_option_features, item_view_owner);
        }
        p["actions_taken_this_round"] = player.actions_taken_this_round;
        p["board_move_age"] = player.board_move_age;
        py::dict anti_loop;
        anti_loop["contract_id"] = player.anti_loop_history.contract_id;
        anti_loop["contract_version"] = player.anti_loop_history.contract_version;
        anti_loop["current_round"] = player.anti_loop_history.current_round;
        anti_loop["state_window_rounds"] = player.anti_loop_history.state_window_rounds;
        anti_loop["position_history_hashes"] = player.anti_loop_history.position_history_hashes;
        py::list position_history;
        for (const auto& position : player.anti_loop_history.position_history) {
            py::dict row;
            row["board_unit_identities"] = position.board_unit_identities;
            row["bench_unit_identities"] = position.bench_unit_identities;
            row["fingerprint"] = position.fingerprint;
            position_history.append(std::move(row));
        }
        anti_loop["position_history"] = std::move(position_history);
        anti_loop["state_visit_hashes"] = player.anti_loop_history.state_visit_hashes;
        anti_loop["state_visit_counts"] = player.anti_loop_history.state_visit_counts;
        anti_loop["state_visit_rounds"] = player.anti_loop_history.state_visit_rounds;
        anti_loop["state_visit_repeated"] = player.anti_loop_history.state_visit_repeated;
        py::list move_history;
        for (const auto& move : player.anti_loop_history.move_history) {
            py::dict row;
            row["move_type"] = move.move_type;
            row["source"] = move.source;
            row["target"] = move.target;
            row["unit_uuid"] = move.unit_uuid;
            row["displaced_unit_uuid"] = move.displaced_unit_uuid;
            move_history.append(std::move(row));
        }
        anti_loop["move_history"] = std::move(move_history);
        py::list blocked_moves;
        for (const auto& move : player.anti_loop_history.blocked_moves) {
            py::dict row;
            row["move_type"] = move.move_type;
            row["source"] = move.source;
            row["target"] = move.target;
            row["unit_uuid"] = move.unit_uuid;
            row["displaced_unit_uuid"] = move.displaced_unit_uuid;
            blocked_moves.append(std::move(row));
        }
        anti_loop["blocked_moves"] = std::move(blocked_moves);
        p["anti_loop_history"] = std::move(anti_loop);
        p["last_item_action_kind"] = player.last_item_action_kind;
        p["last_item_id"] = player.last_item_id;
        p["last_item_first_component"] = player.last_item_first_component;
        p["last_item_second_component"] = player.last_item_second_component;
        p["last_item_target_uuid"] = player.last_item_target_uuid;
        p["last_item_target_slot"] = player.last_item_target_slot;
        p["last_item_target_on_board"] = player.last_item_target_on_board;
        p["last_item_fit"] = player.last_item_fit;
        p["last_item_immediate_strength"] = player.last_item_immediate_strength;
        p["last_item_role_alignment"] = player.last_item_role_alignment;
        p["last_item_assignment_reward"] = player.last_item_assignment_reward;
        if (include_masks) p["action_masks"] = masks_to_dict(player.masks);
        return p;

}

py::dict audit_snapshot_to_dict(
    const tft::AuditSnapshot& snapshot,
    bool include_masks = true,
    bool include_combat_events = true,
    bool include_players = true
) {
    py::dict result;
    result["contract_id"] = snapshot.contract_id;
    result["contract_version"] = snapshot.contract_version;
    result["board_geometry_id"] = snapshot.board_geometry_id;
    result["board_geometry_version"] = snapshot.board_geometry_version;
    result["board_rows"] = snapshot.board_rows;
    result["board_columns"] = snapshot.board_columns;
    result["board_position_formula"] = snapshot.board_position_formula;
    result["source_namespace"] = snapshot.source_namespace;
    result["producer"] = snapshot.producer;
    result["engine_instance_id"] = snapshot.engine_instance_id;
    result["episode_id"] = snapshot.episode_id;
    result["snapshot_sequence"] = snapshot.snapshot_sequence;
    result["player_decision_sequences"] = snapshot.player_decision_sequences;
    result["round"] = snapshot.round;
    result["stage"] = snapshot.stage;
    result["finished"] = snapshot.finished;
    result["combat_sequence"] = snapshot.combat_sequence;
    result["temporal_contract_id"] = snapshot.temporal_contract_id;
    result["temporal_contract_version"] = snapshot.temporal_contract_version;
    result["temporal_retention_events"] = snapshot.temporal_retention_events;
    result["temporal_history_complete"] = snapshot.temporal_history_complete;
    py::list temporal_events;
    for (const auto& event : snapshot.temporal_events) {
        py::dict row;
        row["contract_id"] = event.contract_id;
        row["contract_version"] = event.contract_version;
        row["event_id"] = event.event_id;
        row["event_type"] = event.event_type;
        row["scope"] = event.scope;
        row["engine_instance_id"] = event.engine_instance_id;
        row["episode_id"] = event.episode_id;
        row["global_sequence"] = event.global_sequence;
        row["player_sequence"] = event.player_sequence;
        row["player_id"] = event.player_id;
        row["round"] = event.round;
        row["stage"] = event.stage;
        row["causal_event_id"] = event.causal_event_id;
        row["source_player_decision_sequence"] = event.source_player_decision_sequence;
        row["observed_player_decision_sequence"] = event.observed_player_decision_sequence;
        row["fact_source"] = event.fact_source;
        row["transition_kind"] = event.transition_kind;
        row["identity_before"] = event.identity_before;
        row["identity_after"] = event.identity_after;
        row["unit_uuid"] = event.unit_uuid;
        row["related_unit_uuid"] = event.related_unit_uuid;
        row["resource"] = event.resource;
        row["delta"] = event.delta;
        row["value_before"] = event.value_before;
        row["value_after"] = event.value_after;
        row["delayed"] = event.delayed;
        temporal_events.append(std::move(row));
    }
    result["temporal_events"] = std::move(temporal_events);
    result["temporal_causal_anchor_ids"] = snapshot.temporal_causal_anchor_ids;
    result["combat_damage_events_truncated"] = snapshot.combat_damage_events_truncated;
    result["combat_attack_events_truncated"] = snapshot.combat_attack_events_truncated;
    result["combat_death_events_truncated"] = snapshot.combat_death_events_truncated;
    if (include_combat_events) {
            py::list combat_damage_events;
        for (const auto& event : snapshot.combat_damage_events) {
            py::dict row;
            row["combat_sequence"] = event.combat_sequence;
            row["timestamp"] = event.timestamp;
            row["source_unit_id"] = event.source_unit_id;
            row["target_unit_id"] = event.target_unit_id;
            row["source_player_id"] = event.source_player_id;
            row["target_player_id"] = event.target_player_id;
            row["source_unit_uuid"] = event.source_unit_uuid;
            row["target_unit_uuid"] = event.target_unit_uuid;
            row["damage_type"] = event.damage_type;
            row["raw_damage"] = event.raw_damage;
            row["final_damage"] = event.final_damage;
            row["critical"] = event.critical;
            row["ability_damage"] = event.ability_damage;
            combat_damage_events.append(std::move(row));
    }
        result["combat_damage_events"] = std::move(combat_damage_events);
        py::list combat_attack_events;
        for (const auto& event : snapshot.combat_attack_events) {
            py::dict row;
            row["combat_sequence"] = event.combat_sequence;
            row["timestamp"] = event.timestamp;
            row["source_unit_id"] = event.source_unit_id;
            row["target_unit_id"] = event.target_unit_id;
            row["source_player_id"] = event.source_player_id;
            row["target_player_id"] = event.target_player_id;
            row["source_unit_uuid"] = event.source_unit_uuid;
            row["target_unit_uuid"] = event.target_unit_uuid;
            row["critical"] = event.critical;
            row["damage"] = event.damage;
            combat_attack_events.append(std::move(row));
    }
        result["combat_attack_events"] = std::move(combat_attack_events);
        py::list combat_death_events;
        for (const auto& event : snapshot.combat_death_events) {
            py::dict row;
            row["combat_sequence"] = event.combat_sequence;
            row["timestamp"] = event.timestamp;
            row["unit_id"] = event.unit_id;
            row["killer_unit_id"] = event.killer_unit_id;
            row["unit_player_id"] = event.unit_player_id;
            row["killer_player_id"] = event.killer_player_id;
            row["unit_uuid"] = event.unit_uuid;
            row["killer_unit_uuid"] = event.killer_unit_uuid;
            combat_death_events.append(std::move(row));
    }
        result["combat_death_events"] = std::move(combat_death_events);
    }
    py::list economy_resolution_events;
    for (const auto& event : snapshot.economy_resolution_events) {
        py::dict row;
        row["contract_id"] = event.contract_id;
        row["contract_version"] = event.contract_version;
        row["source_namespace"] = event.source_namespace;
        row["producer"] = event.producer;
        row["player_id"] = event.player_id;
        row["resolved_after_round"] = event.resolved_after_round;
        row["income_for_round"] = event.income_for_round;
        row["old_gold"] = event.old_gold;
        row["gold_before_interest"] = event.gold_before_interest;
        row["gold_before_income"] = event.gold_before_income;
        row["new_gold"] = event.new_gold;
        row["base_gold"] = event.base_gold;
        row["interest_gold"] = event.interest_gold;
        row["streak_gold"] = event.streak_gold;
        row["win_gold"] = event.win_gold;
        row["total_gold"] = event.total_gold;
        row["old_level"] = event.old_level;
        row["new_level"] = event.new_level;
        row["leveled_up"] = event.leveled_up;
        row["xp"] = event.xp;
        row["xp_to_next"] = event.xp_to_next;
        economy_resolution_events.append(std::move(row));
    }
    result["economy_resolution_events"] = std::move(economy_resolution_events);
    py::list pvp_result_credit_events;
    for (const auto& event : snapshot.pvp_result_credit_events) {
        py::dict row;
        row["combat_sequence"] = event.combat_sequence;
        row["contract_id"] = event.contract_id;
        row["contract_version"] = event.contract_version;
        row["source_namespace"] = event.source_namespace;
        row["producer"] = event.producer;
        row["winner_player_id"] = event.winner_player_id;
        row["loser_player_id"] = event.loser_player_id;
        row["gold_before_credit"] = event.gold_before_credit;
        row["gold_after_credit"] = event.gold_after_credit;
        row["credited_gold"] = event.credited_gold;
        row["win_streak_before"] = event.win_streak_before;
        row["win_streak_after"] = event.win_streak_after;
        pvp_result_credit_events.append(std::move(row));
    }
    result["pvp_result_credit_events"] = std::move(pvp_result_credit_events);
    const auto& pool = snapshot.shared_pool;
    py::dict pool_dict;
    pool_dict["contract_id"] = pool.contract_id;
    pool_dict["contract_version"] = pool.contract_version;
    pool_dict["producer"] = pool.producer;
    pool_dict["catalog_fingerprint"] = pool.catalog_fingerprint;
    pool_dict["total_available"] = pool.total_available;
    py::list pool_champions;
    for (const auto& champion : pool.champions) {
        py::dict row;
        row["champion_internal_id"] = champion.champion_internal_id;
        row["champion_id"] = champion.champion_id;
        row["cost"] = champion.cost;
        row["initial_count"] = champion.initial_count;
        row["available_count"] = champion.available_count;
        pool_champions.append(std::move(row));
    }
    pool_dict["champions"] = std::move(pool_champions);
    result["shared_pool"] = std::move(pool_dict);
    if (include_players) {
        py::list players;
        for (const auto& player : snapshot.players) {
            players.append(audit_player_snapshot_to_dict(player, include_masks));
        }
        result["players"] = std::move(players);
    }
    return result;
}


class NativeAuditSnapshotHandle {
public:
    explicit NativeAuditSnapshotHandle(
        std::shared_ptr<const tft::AuditSnapshot> snapshot
    ) : snapshot_(std::move(snapshot)) {
        if (!snapshot_) {
            throw std::invalid_argument("Native audit snapshot handle is empty.");
        }
        const auto upper = snapshot_->combat_sequence;
        const auto validate_sequence = [upper](std::uint64_t sequence) {
            if (sequence == 0 || sequence > upper) {
                throw std::runtime_error("Invalid combat event sequence in native snapshot.");
            }
        };
        for (const auto& event : snapshot_->combat_damage_events) validate_sequence(event.combat_sequence);
        for (const auto& event : snapshot_->combat_attack_events) validate_sequence(event.combat_sequence);
        for (const auto& event : snapshot_->combat_death_events) validate_sequence(event.combat_sequence);

        // One capsule pins this immutable snapshot for every player view.
        // Individual NumPy arrays retain the capsule as their base, so they
        // remain valid even after this handle is released.
        auto* pinned_owner =
            new std::shared_ptr<const tft::AuditSnapshot>(snapshot_);
        item_view_owner_ = py::capsule(pinned_owner, [](void* pointer) {
            delete static_cast<std::shared_ptr<const tft::AuditSnapshot>*>(pointer);
        });
    }

    const tft::AuditSnapshot& snapshot() const noexcept { return *snapshot_; }

    py::object to_envelope_dict() const {
        // The training adapter consumes envelope metadata separately from
        // player records. Keep this cache independent from public to_dict().
        if (!frozen_envelope_cache_) {
            py::object mutable_envelope =
                audit_snapshot_to_dict(*snapshot_, false, false, false);
            frozen_envelope_cache_ =
                py::module_::import("immutable_snapshot")
                    .attr("freeze_snapshot")(mutable_envelope);
        }
        return frozen_envelope_cache_;
    }

    py::object to_dict() const {
        // Preserve the public complete-snapshot contract for existing callers.
        if (!frozen_snapshot_cache_) {
            py::object mutable_snapshot =
                audit_snapshot_to_dict(*snapshot_, false, false, true);
            frozen_snapshot_cache_ =
                py::module_::import("immutable_snapshot")
                    .attr("freeze_snapshot")(mutable_snapshot);
        }
        return frozen_snapshot_cache_;
    }

    py::dict player(std::size_t index) const {
        if (index >= snapshot_->players.size()) {
            throw py::index_error("native snapshot player index out of range");
        }

        // Every view shares the handle's single snapshot-pinning capsule.
        // NumPy retains its base object independently of this handle.
        return audit_player_snapshot_to_dict(
            snapshot_->players[index],
            false,
            item_view_owner_
        );
    }

    std::size_t player_count() const noexcept {
        return snapshot_->players.size();
    }

    std::shared_ptr<const tft::AuditSnapshot> shared_snapshot() const noexcept {
        return snapshot_;
    }

    py::list keys() const {
        static constexpr const char* fields[] = {
            "contract_id",
            "contract_version",
            "board_geometry_id",
            "board_geometry_version",
            "board_rows",
            "board_columns",
            "board_position_formula",
            "source_namespace",
            "producer",
            "engine_instance_id",
            "episode_id",
            "snapshot_sequence",
            "player_decision_sequences",
            "round",
            "stage",
            "finished",
            "combat_sequence",
            "temporal_contract_id",
            "temporal_contract_version",
            "temporal_retention_events",
            "temporal_history_complete",
            "temporal_events",
            "temporal_causal_anchor_ids",
            "combat_damage_events_truncated",
            "combat_attack_events_truncated",
            "combat_death_events_truncated",
            "economy_resolution_events",
            "pvp_result_credit_events",
            "shared_pool",
            "players",
            "combat_damage_events",
            "combat_attack_events",
            "combat_death_events"
        };
        py::list result;
        for (const auto* field : fields) result.append(field);
        return result;
    }

    py::object item(const std::string& field) const {
        if (field == "combat_damage_events" ||
            field == "combat_attack_events" ||
            field == "combat_death_events") {
            return combat_events(field);
        }
        const py::object values = to_dict();
        PyObject* value = PyDict_GetItemString(values.ptr(), field.c_str());
        if (value == nullptr) {
            throw py::key_error(field);
        }
        return py::reinterpret_borrow<py::object>(value);
    }

    py::object get(
        const std::string& field,
        py::object default_value = py::none()
    ) const {
        if (field == "combat_damage_events" ||
            field == "combat_attack_events" ||
            field == "combat_death_events") {
            return combat_events(field);
        }
        const py::object values = to_dict();
        PyObject* value = PyDict_GetItemString(values.ptr(), field.c_str());
        if (value == nullptr) return default_value;
        return py::reinterpret_borrow<py::object>(value);
    }

    py::list combat_events(const std::string& field) const {
        py::list result;
        if (field == "combat_damage_events") {
            for (const auto& event : snapshot_->combat_damage_events) {
                py::dict row;
                row["combat_sequence"] = event.combat_sequence;
                row["timestamp"] = event.timestamp;
                row["source_unit_id"] = event.source_unit_id;
                row["target_unit_id"] = event.target_unit_id;
                row["source_player_id"] = event.source_player_id;
                row["target_player_id"] = event.target_player_id;
                row["source_unit_uuid"] = event.source_unit_uuid;
                row["target_unit_uuid"] = event.target_unit_uuid;
                row["damage_type"] = event.damage_type;
                row["raw_damage"] = event.raw_damage;
                row["final_damage"] = event.final_damage;
                row["critical"] = event.critical;
                row["ability_damage"] = event.ability_damage;
                result.append(std::move(row));
            }
            return result;
        }
        if (field == "combat_attack_events") {
            for (const auto& event : snapshot_->combat_attack_events) {
                py::dict row;
                row["combat_sequence"] = event.combat_sequence;
                row["timestamp"] = event.timestamp;
                row["source_unit_id"] = event.source_unit_id;
                row["target_unit_id"] = event.target_unit_id;
                row["source_player_id"] = event.source_player_id;
                row["target_player_id"] = event.target_player_id;
                row["source_unit_uuid"] = event.source_unit_uuid;
                row["target_unit_uuid"] = event.target_unit_uuid;
                row["critical"] = event.critical;
                row["damage"] = event.damage;
                result.append(std::move(row));
            }
            return result;
        }
        if (field == "combat_death_events") {
            for (const auto& event : snapshot_->combat_death_events) {
                py::dict row;
                row["combat_sequence"] = event.combat_sequence;
                row["timestamp"] = event.timestamp;
                row["unit_id"] = event.unit_id;
                row["killer_unit_id"] = event.killer_unit_id;
                row["unit_player_id"] = event.unit_player_id;
                row["killer_player_id"] = event.killer_player_id;
                row["unit_uuid"] = event.unit_uuid;
                row["killer_unit_uuid"] = event.killer_unit_uuid;
                result.append(std::move(row));
            }
            return result;
        }
        throw py::key_error(field);
    }

public:

private:
    std::shared_ptr<const tft::AuditSnapshot> snapshot_;
    py::object item_view_owner_;
    mutable py::object frozen_snapshot_cache_;
    mutable py::object frozen_envelope_cache_;
};


class NativeSemanticProjectionCarrierHandle {
public:
    explicit NativeSemanticProjectionCarrierHandle(
        std::shared_ptr<const tft::SemanticProjectionCarrier> carrier
    ) : carrier_(std::move(carrier)) {
        if (!carrier_) {
            throw std::invalid_argument("Native semantic projection carrier handle is empty.");
        }
    }

    const tft::SemanticProjectionCarrier& carrier() const noexcept {
        return *carrier_;
    }

private:
    std::shared_ptr<const tft::SemanticProjectionCarrier> carrier_;
};


std::map<std::string, std::int32_t> semantic_catalog_from_mapping(
    const py::dict& catalog_map
) {
    std::map<std::string, std::int32_t> catalog;
    std::set<std::int32_t> observed_ids;
    for (const auto& entry : catalog_map) {
        const auto name = py::cast<std::string>(entry.first);
        const auto id = py::cast<std::int32_t>(entry.second);
        if (name.empty() || id < 0 || !observed_ids.insert(id).second)
            throw std::invalid_argument("Native semantic catalog contains invalid or duplicate identities.");
        catalog.emplace(name, id);
    }
    if (catalog.empty())
        throw std::invalid_argument("Native semantic catalog cannot be empty.");
    return catalog;
}

class NativeSemanticCatalog {
public:
    NativeSemanticCatalog(
        const py::dict& catalog_map,
        const std::string& expected_catalog_fingerprint,
        const std::string& semantic_contract_hash
    )
        : catalog_(semantic_catalog_from_mapping(catalog_map)),
          catalog_fingerprint_(expected_catalog_fingerprint),
          semantic_contract_hash_(semantic_contract_hash) {
        if (catalog_fingerprint_.size() != 64 || semantic_contract_hash_.size() != 64)
            throw std::invalid_argument("Native semantic catalog requires versioned SHA-256 identities.");
        tft::semantic_v9::json canonical = tft::semantic_v9::json::object();
        for (const auto& [name, id] : catalog_)
            canonical[name] = id;
        const auto actual = tft::semantic::sha256_hex(canonical.dump(-1, ' ', false));
        if (actual != catalog_fingerprint_)
            throw std::invalid_argument("Native semantic catalog fingerprint does not match its entries.");
    }

    const std::map<std::string, std::int32_t>& entries() const noexcept { return catalog_; }
    const std::string& catalog_fingerprint() const noexcept { return catalog_fingerprint_; }
    const std::string& semantic_contract_hash() const noexcept { return semantic_contract_hash_; }

private:
    const std::map<std::string, std::int32_t> catalog_;
    const std::string catalog_fingerprint_;
    const std::string semantic_contract_hash_;
};

struct NativeSemanticIdentityRow {
    std::string engine_instance_id;
    std::uint64_t episode_id{0};
    std::uint64_t decision_sequence{0};
    std::uint64_t player_decision_sequence{0};
    std::int32_t player_id{-1};
    std::uint32_t round{0};
    std::int64_t lobby_index{0};
    tft::semantic_v9::json strategic_owner_provenance;
};

class NativeSemanticIdentityRows {
public:
    explicit NativeSemanticIdentityRows(std::vector<NativeSemanticIdentityRow> rows)
        : rows_(std::move(rows)) {}
    std::size_t size() const noexcept { return rows_.size(); }
    py::dict at(py::ssize_t index) const {
        if (index < 0) index += static_cast<py::ssize_t>(rows_.size());
        if (index < 0 || index >= static_cast<py::ssize_t>(rows_.size()))
            throw py::index_error();
        const auto& row = rows_[static_cast<std::size_t>(index)];
        py::dict result;
        result["engine_instance_id"] = row.engine_instance_id;
        result["episode_id"] = row.episode_id;
        result["decision_sequence"] = row.decision_sequence;
        result["player_decision_sequence"] = row.player_decision_sequence;
        result["player_id"] = row.player_id;
        result["round"] = row.round;
        result["lobby_index"] = row.lobby_index;
        result["strategic_owner_provenance"] = py::module_::import("json").attr("loads")(row.strategic_owner_provenance.dump());
        return result;
    }
private:
    std::vector<NativeSemanticIdentityRow> rows_;
};

struct NativeSemanticEntityIdentityRow {
    std::array<bool, 42> occupied{};
    std::array<std::string, 42> unit_uuids{};
    std::array<std::uint64_t, 5> shop_offer_revisions{};
};

class NativeSemanticEntityIdentityRows {
public:
    explicit NativeSemanticEntityIdentityRows(std::vector<NativeSemanticEntityIdentityRow> rows)
        : rows_(std::move(rows)) {}
    std::size_t size() const noexcept { return rows_.size(); }
    py::dict at(py::ssize_t index) const {
        if (index < 0) index += static_cast<py::ssize_t>(rows_.size());
        if (index < 0 || index >= static_cast<py::ssize_t>(rows_.size()))
            throw py::index_error();
        const auto& row = rows_[static_cast<std::size_t>(index)];
        py::dict result;
        py::tuple occupied(42), unit_uuids(42), shop_revisions(5);
        for (std::size_t slot = 0; slot < 42; ++slot) {
            occupied[slot] = row.occupied[slot];
            unit_uuids[slot] = row.unit_uuids[slot];
        }
        for (std::size_t slot = 0; slot < 5; ++slot)
            shop_revisions[slot] = row.shop_offer_revisions[slot];
        result["occupied"] = std::move(occupied);
        result["unit_uuids"] = std::move(unit_uuids);
        result["shop_offer_revisions"] = std::move(shop_revisions);
        return result;
    }
private:
    std::vector<NativeSemanticEntityIdentityRow> rows_;
};

template <typename SnapshotAt>
py::dict semantic_projection_from_native_carriers(
    std::size_t snapshot_count,
    SnapshotAt&& snapshot_at,
    const std::map<std::string, std::int32_t>& catalog,
    const std::string& contract_hash
) {
    constexpr std::size_t numeric_dim = 7960;
    const auto lobby_count = static_cast<py::ssize_t>(snapshot_count);
    if (lobby_count <= 0) throw py::value_error("semantic projection requires at least one native snapshot");
    py::array_t<float> numeric({lobby_count, static_cast<py::ssize_t>(tft::kPlayersPerLobby),
        static_cast<py::ssize_t>(numeric_dim)});
    py::array_t<std::int64_t> champion_ids(py::array::ShapeContainer{
        lobby_count, static_cast<py::ssize_t>(tft::kPlayersPerLobby), static_cast<py::ssize_t>(42)});
    py::array_t<std::int64_t> trait_ids(py::array::ShapeContainer{
        lobby_count, static_cast<py::ssize_t>(tft::kPlayersPerLobby),
        static_cast<py::ssize_t>(42), static_cast<py::ssize_t>(10)});
    auto* numeric_data = numeric.mutable_data();
    auto* champion_data = champion_ids.mutable_data();
    auto* trait_data = trait_ids.mutable_data();
    py::list hashes;
    std::vector<NativeSemanticIdentityRow> identities;
    std::vector<NativeSemanticEntityIdentityRow> entity_identity;
    identities.reserve(static_cast<std::size_t>(lobby_count) * tft::kPlayersPerLobby);
    entity_identity.reserve(static_cast<std::size_t>(lobby_count) * tft::kPlayersPerLobby);
    std::string item_catalog_hash;
    std::vector<double> numeric_scratch;
    numeric_scratch.reserve(numeric_dim);

    // The champion catalog is immutable for this projection batch. Build its
    // reverse ID index once, then reuse it for all eight players in every
    // supplied lobby instead of rebuilding/scanning it inside project_player.
    std::vector<std::int32_t> catalog_internal_ids;
    catalog_internal_ids.reserve(catalog.size());
    for (const auto& [_, internal_id] : catalog)
        catalog_internal_ids.push_back(internal_id);
    std::sort(catalog_internal_ids.begin(), catalog_internal_ids.end());
    catalog_internal_ids.erase(
        std::unique(catalog_internal_ids.begin(), catalog_internal_ids.end()),
        catalog_internal_ids.end());

    const auto& item_catalog_source = snapshot_at(0);
    const auto& item_catalog_player = item_catalog_source.players[0];
    const auto shared_item_catalog_fingerprint =
        tft::semantic_v9::item_catalog_fingerprint(item_catalog_player);
    // Trait identities are catalog-static; share resolved IDs across every
    // player and lobby in this projection batch.
    std::unordered_map<std::string, std::uint32_t> shared_trait_ids;
    shared_trait_ids.reserve(128);

    for (py::ssize_t lobby_index = 0; lobby_index < lobby_count; ++lobby_index) {
        const auto& snapshot = snapshot_at(static_cast<std::size_t>(lobby_index));

        for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
            auto projected = tft::semantic_v9::project_player(
                snapshot, static_cast<std::size_t>(lobby_index), player, catalog, numeric_scratch,
                &catalog_internal_ids, &shared_item_catalog_fingerprint, &item_catalog_source,
                &shared_trait_ids);
            const auto row = static_cast<std::size_t>(lobby_index) * tft::kPlayersPerLobby + player;
            if (numeric_scratch.size() != numeric_dim)
                throw std::runtime_error("semantic numeric scratch buffer dimension mismatch");
            std::transform(numeric_scratch.begin(), numeric_scratch.end(),
                numeric_data + row * numeric_dim,
                [](double value) { return static_cast<float>(value); });
            std::copy(projected.champion_ids.begin(), projected.champion_ids.end(),
                champion_data + row * 42);
            for (std::size_t slot = 0; slot < 42; ++slot) {
                std::copy(projected.trait_ids[slot].begin(), projected.trait_ids[slot].end(),
                    trait_data + row * 42 * 10 + slot * 10);
            }
            hashes.append(projected.sha256);

            identities.push_back(NativeSemanticIdentityRow{
                snapshot.engine_instance_id,
                snapshot.episode_id,
                snapshot.snapshot_sequence,
                snapshot.player_decision_sequences[player],
                snapshot.players[player].player_id,
                snapshot.round,
                static_cast<std::int64_t>(lobby_index),
                projected.identity.at("strategic_owner_provenance")
            });
            entity_identity.push_back(NativeSemanticEntityIdentityRow{
                projected.occupied,
                projected.unit_uuids,
                projected.shop_offer_revisions
            });

            if (item_catalog_hash.empty()) item_catalog_hash = projected.item_catalog_sha256;
            else if (item_catalog_hash != projected.item_catalog_sha256)
                throw std::runtime_error("native players disagree on item catalog fingerprint");
        }
    }

    numeric.attr("setflags")(false);
    champion_ids.attr("setflags")(false);
    trait_ids.attr("setflags")(false);

    // The flattened v9 carrier is the single allocation. Item-block views
    // retain this allocation directly, without pinning the batch or snapshots.
    py::object item_view_owner = numeric;
    constexpr py::ssize_t global_offset = 72;
    constexpr py::ssize_t entity_width = 42 * 45;
    constexpr py::ssize_t item_offset = global_offset + entity_width;
    const auto make_item_view = [&](py::ssize_t offset,
                                    std::vector<py::ssize_t> shape) {
        if (shape.size() < 3)
            throw std::runtime_error("semantic item view requires lobby, player and feature dimensions");
        std::vector<py::ssize_t> strides(shape.size());
        py::ssize_t stride = static_cast<py::ssize_t>(sizeof(float));
        for (std::size_t i = shape.size(); i-- > 2;) {
            strides[i] = stride;
            stride *= shape[i];
        }
        // The numeric carrier is row-major [lobby, player, 7960]. A feature
        // block is therefore a zero-copy strided view: each player row starts
        // at the next full semantic row, not immediately after the prior
        // player's slice. Claiming C-contiguity here would silently read
        // unrelated features as the next player's item block.
        strides[1] = static_cast<py::ssize_t>(numeric_dim * sizeof(float));
        strides[0] = static_cast<py::ssize_t>(tft::kPlayersPerLobby * numeric_dim * sizeof(float));
        py::array view(
            py::dtype::of<float>(), shape, strides,
            numeric_data + offset, item_view_owner
        );
        view.attr("setflags")(false);
        return view;
    };
    py::dict item_blocks;
    py::ssize_t item_cursor = item_offset;
    const auto add_item_block = [&](const char* name,
                                    std::initializer_list<py::ssize_t> tail_shape,
                                    py::ssize_t element_count) {
        std::vector<py::ssize_t> shape{
            lobby_count, static_cast<py::ssize_t>(tft::kPlayersPerLobby)
        };
        shape.insert(shape.end(), tail_shape.begin(), tail_shape.end());
        item_blocks[name] = make_item_view(item_cursor, std::move(shape));
        item_cursor += element_count;
    };
    add_item_block("components", {10}, 10);
    add_item_block("inventory", {9, 17}, 9 * 17);
    add_item_block("recipes", {100, 17}, 100 * 17);
    add_item_block("inventory_target_fit", {9, 37}, 9 * 37);
    add_item_block("recipe_target_fit", {100, 37}, 100 * 37);
    item_cursor += 3;  // anvil state is exposed separately below
    add_item_block("anvil_options", {9, 11}, 9 * 11);
    if (item_cursor != static_cast<py::ssize_t>(numeric_dim))
        throw std::runtime_error("native semantic item block offsets do not cover v9 carrier");
    item_blocks["anvil_state"] = make_item_view(
        item_offset + 10 + 9 * 17 + 100 * 17 + 9 * 37 + 100 * 37,
        {lobby_count, static_cast<py::ssize_t>(tft::kPlayersPerLobby), 3}
    );

    py::dict result;
    result["numeric"] = numeric;
    result["item_blocks"] = std::move(item_blocks);
    result["champion_ids"] = std::move(champion_ids);
    result["trait_ids"] = std::move(trait_ids);
    result["hashes"] = std::move(hashes);
    result["identities"] = std::make_shared<NativeSemanticIdentityRows>(std::move(identities));
    result["entity_identity"] = std::make_shared<NativeSemanticEntityIdentityRows>(std::move(entity_identity));
    // Variable-length composition alternatives remain a structured sidecar;
    // they are intentionally excluded from the fixed-width semantic-v9 vector.
    py::list composition_candidates;
    const auto json_loads = py::module_::import("json").attr("loads");
    for (py::ssize_t lobby_index = 0; lobby_index < lobby_count; ++lobby_index) {
        py::list lobby_candidates;
        const auto& snapshot = snapshot_at(static_cast<std::size_t>(lobby_index));
        for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
            const auto& candidate_set_json =
                snapshot.players[player].strategic_state.composition_candidate_set_json;
            if (!candidate_set_json.empty())
                lobby_candidates.append(json_loads(candidate_set_json));
            else
                lobby_candidates.append(py::none());
        }
        composition_candidates.append(std::move(lobby_candidates));
    }
    result["composition_candidates"] = std::move(composition_candidates);
    if (item_catalog_hash.empty()) result["item_catalog_sha256"] = py::none();
    else result["item_catalog_sha256"] = item_catalog_hash;
    result["contract_id"] = "tft.ppo.semantic-native-state.v9";
    result["contract_hash"] = contract_hash;
    return result;
}


py::dict reset_to_dict(tft::ResetResult reset, bool include_numeric_transport = true, bool include_semantic_carrier = false) {
    py::dict result;

    if (include_numeric_transport) {
        result["observations"] = observations_to_array(
            reset.observations,
            reset.observation_dim
        );
        result["action_masks"] = masks_to_packed_array(reset.action_masks);
    }

    result["engine_instance_id"] = reset.engine_instance_id;
    result["episode_id"] = reset.episode_id;
    result["decision_sequence"] = reset.decision_sequence;
    result["player_decision_sequences"] = reset.player_decision_sequences;
    if (!reset.native_decision_state)
        throw std::runtime_error("Reset result has no immutable native decision-state owner.");
    auto decision_state_owner = std::move(reset.native_decision_state);
    if (decision_state_owner->audit_snapshot) {
        result["native_state_snapshot"] = NativeAuditSnapshotHandle(
            std::shared_ptr<const tft::AuditSnapshot>(
                decision_state_owner, decision_state_owner->audit_snapshot.get())
        );
    }
    if (include_semantic_carrier) {
        result["native_semantic_projection_carrier"] = NativeSemanticProjectionCarrierHandle(
            std::shared_ptr<const tft::SemanticProjectionCarrier>(
                decision_state_owner, &decision_state_owner->semantic_projection)
        );
    }
    result["round"] = decision_state_owner->semantic_projection.round;
    result["stage"] = decision_state_owner->semantic_projection.stage;
    result["observation_dim"] = reset.observation_dim;

    return result;
}

py::dict action_context_from_step_result(const py::dict& step_result) {
    py::dict action_context;
    action_context["contract_id"] = step_result["action_context_contract_id"];
    action_context["contract_version"] = step_result["action_context_contract_version"];
    action_context["engine_instance_id"] = step_result["engine_instance_id"];
    action_context["episode_id"] = step_result["episode_id"];
    action_context["decision_sequence"] = step_result["decision_sequence"];
    action_context["player_decision_sequences"] = step_result["player_decision_sequences"];
    action_context["combat_reward_round"] = step_result["combat_reward_round"];
    action_context["temporal_history_complete"] = step_result["temporal_history_complete"];
    action_context["action_mask_contract_id"] = step_result["action_mask_contract_id"];
    action_context["action_mask_contract_version"] = step_result["action_mask_contract_version"];
    action_context["action_mask_layout"] = step_result["action_mask_layout"];
    if (step_result.contains("action_masks"))
        action_context["action_masks"] = step_result["action_masks"];
    if (step_result.contains("native_state_snapshot"))
        action_context["native_state_snapshot"] = step_result["native_state_snapshot"];
    action_context["action_traces"] = step_result["action_traces"];
    action_context["action_outcome_events"] = step_result["action_outcome_events"];
    action_context["temporal_events"] = step_result["temporal_events"];
    return action_context;
}

py::dict step_to_dict(
    tft::StepResult step,
    bool include_numeric_transport = true,
    bool include_full_action_context = true,
    bool include_semantic_carrier = false,
    bool include_inspection_context = true,
    bool include_rollout_events = true
) {
    py::dict result;
    result["action_context_contract_id"] = "tft.engine.action-context";
    result["action_context_contract_version"] = 1;
    result["action_mask_contract_id"] = "tft.action-masks.packed";
    result["action_mask_contract_version"] = 1;
    result["action_mask_layout"] = "type,shop,bench_source,board_target,board_source,board_move_target,bench_move_source,bench_to_board_target,item_inventory,item_component_first,item_component_pair,item_target";

    if (include_numeric_transport) {
        result["observations"] = observations_to_array(step.observations, step.observation_dim);
        result["action_masks"] = masks_to_packed_array(step.action_masks);
        py::array_t<float> rewards(8);
        py::array_t<float> action_rewards(8);
        py::array_t<float> combat_rewards(8);
        py::array_t<float> placement_rewards(8);
        py::array_t<bool> dones(8);
        auto reward_out = rewards.mutable_unchecked<1>();
        auto action_reward_out = action_rewards.mutable_unchecked<1>();
        auto combat_reward_out = combat_rewards.mutable_unchecked<1>();
        auto placement_reward_out = placement_rewards.mutable_unchecked<1>();
        auto done_out = dones.mutable_unchecked<1>();
        for (py::ssize_t i = 0; i < 8; ++i) {
            const auto index = static_cast<std::size_t>(i);
            reward_out(i) = step.rewards[index];
            action_reward_out(i) = step.action_rewards[index];
            combat_reward_out(i) = step.combat_rewards[index];
            placement_reward_out(i) = step.placement_rewards[index];
            done_out(i) = step.dones[index] != 0;
        }
        result["rewards"] = std::move(rewards);
        result["action_rewards"] = std::move(action_rewards);
        result["combat_rewards"] = std::move(combat_rewards);
        result["placement_rewards"] = std::move(placement_rewards);
        result["dones"] = std::move(dones);
    }
    result["lobby_done"] = step.lobby_done;
    result["engine_instance_id"] = step.engine_instance_id;
    result["episode_id"] = step.episode_id;
    result["decision_sequence"] = step.decision_sequence;
    result["player_decision_sequences"] = step.player_decision_sequences;
    if (!step.native_decision_state)
        throw std::runtime_error("Step result has no immutable native decision-state owner.");
    auto decision_state_owner = std::move(step.native_decision_state);
    if (decision_state_owner->audit_snapshot) {
        result["native_state_snapshot"] = NativeAuditSnapshotHandle(
            std::shared_ptr<const tft::AuditSnapshot>(
                decision_state_owner, decision_state_owner->audit_snapshot.get())
        );
    }
    if (include_semantic_carrier) {
        result["native_semantic_projection_carrier"] = NativeSemanticProjectionCarrierHandle(
            std::shared_ptr<const tft::SemanticProjectionCarrier>(
                decision_state_owner, &decision_state_owner->semantic_projection)
        );
    }
    result["round"] = step.round;
    result["combat_reward_round"] = step.combat_reward_round;
    result["temporal_history_complete"] = step.temporal_history_complete;
    result["stage"] = step.stage;
    result["alive_players"] = step.alive_players;
    if (include_inspection_context)
        result["players"] = player_info_to_list(step.players);
    if (include_rollout_events) {
        py::list action_traces;
        for (const auto& trace : step.action_traces) {
            py::dict item;
            item["player_id"] = trace.player_id;
            item["requested_action"] = trace.requested_action;
            item["effective_action"] = trace.effective_action;
            item["handler_applied"] = trace.handler_applied;
            item["status_reason"] = trace.status_reason;
            action_traces.append(std::move(item));
        }
        result["action_traces"] = std::move(action_traces);
        py::list action_outcome_events;
        for (const auto& event : step.action_outcome_events) {
            py::dict item;
            item["contract_id"] = event.contract_id;
            item["contract_version"] = event.contract_version;
            item["event_id"] = event.event_id;
            item["engine_instance_id"] = event.engine_instance_id;
            item["episode_id"] = event.episode_id;
            item["player_id"] = event.player_id;
            item["source_player_decision_sequence"] = event.source_player_decision_sequence;
            item["outcome_player_decision_sequence"] = event.outcome_player_decision_sequence;
            item["event_sequence"] = event.event_sequence;
            item["action_type"] = event.action_type;
            item["action_family"] = event.action_family;
            item["requested_action"] = event.requested_action;
            item["normalized_action"] = event.normalized_action;
            item["effective_action"] = event.effective_action;
            item["mask_permitted"] = event.mask_permitted;
            item["preflight_accepted"] = event.preflight_accepted;
            item["handler_applied"] = event.handler_applied;
            item["decision_advanced"] = event.decision_advanced;
            item["execution_status"] = event.execution_status;
            item["status_reason"] = event.status_reason;
            item["status_detail"] = event.status_detail;
            item["action_efficiency_contract_id"] = event.action_efficiency_contract_id;
            item["action_efficiency_contract_version"] = event.action_efficiency_contract_version;
            item["action_efficiency_evidence_available"] = event.action_efficiency_evidence_available;
            item["action_efficiency_prior_repeats"] = event.action_efficiency_prior_repeats;
            item["action_efficiency_reward"] = event.action_efficiency_reward;
            item["candidate_unit_uuids"] = event.candidate_unit_uuids;
            item["affected_unit_uuids"] = event.affected_unit_uuids;
            item["catalog_champion_id"] = event.catalog_champion_id;
            item["item_action_kind"] = event.item_action_kind;
            item["item_id"] = event.item_id;
            item["item_assignment_contract_id"] = event.item_assignment_contract_id;
            item["item_assignment_contract_version"] = event.item_assignment_contract_version;
            item["item_assignment_evidence_available"] = event.item_assignment_evidence_available;
            item["item_assignment_immediate_strength"] = event.item_assignment_immediate_strength;
            item["item_assignment_composition_fit"] = event.item_assignment_composition_fit;
            item["item_assignment_role_alignment"] = event.item_assignment_role_alignment;
            item["item_assignment_stage"] = event.item_assignment_stage;
            item["item_assignment_reward"] = event.item_assignment_reward;
            item["first_component_id"] = event.first_component_id;
            item["second_component_id"] = event.second_component_id;
            item["gold_before"] = event.gold_before;
            item["gold_after"] = event.gold_after;
            item["gold_delta"] = event.gold_delta;
            item["xp_before"] = event.xp_before;
            item["xp_after"] = event.xp_after;
            item["level_before"] = event.level_before;
            item["level_after"] = event.level_after;
            item["action_cost"] = event.action_cost;
            item["sale_proceeds"] = event.sale_proceeds;
            item["auto_merge"] = event.auto_merge;
            item["board_quality_contract_id"] = event.board_quality_contract_id;
            item["board_quality_contract_version"] = event.board_quality_contract_version;
            item["board_quality_evidence_available"] = event.board_quality_evidence_available;
            item["board_quality_score_before"] = event.board_quality_score_before;
            item["board_quality_score_after"] = event.board_quality_score_after;
            item["board_quality_shadow_reward"] = event.board_quality_shadow_reward;
            item["board_quality_action_cost"] = event.board_quality_action_cost;
            item["board_quality_stage"] = event.board_quality_stage;
            item["economic_reward_contract_id"] = event.economic_reward_contract_id;
            item["economic_reward_contract_version"] = event.economic_reward_contract_version;
            item["economic_reward_evidence_available"] = event.economic_reward_evidence_available;
            item["economic_reward"] = event.economic_reward;
            item["economic_interest_reward"] = event.economic_interest_reward;
            item["economic_xp_reward"] = event.economic_xp_reward;
            item["economic_shop_opportunity_reward"] = event.economic_shop_opportunity_reward;
            item["economic_interest_before"] = event.economic_interest_before;
            item["economic_interest_after"] = event.economic_interest_after;
            item["economic_xp_progress_before"] = event.economic_xp_progress_before;
            item["economic_xp_progress_after"] = event.economic_xp_progress_after;
            item["economic_xp_to_next_before"] = event.economic_xp_to_next_before;
            item["economic_xp_to_next_after"] = event.economic_xp_to_next_after;
            item["economic_shop_opportunity_before"] = event.economic_shop_opportunity_before;
            item["economic_shop_opportunity_after"] = event.economic_shop_opportunity_after;
            item["economic_capacity_pressure"] = event.economic_capacity_pressure;
            item["economic_board_count_before"] = event.economic_board_count_before;
            item["economic_level_before"] = event.economic_level_before;
            item["economic_bench_reserve_available"] = event.economic_bench_reserve_available;
            item["economic_hp_before"] = event.economic_hp_before;
            item["economic_win_streak_before"] = event.economic_win_streak_before;
            item["economic_loss_streak_before"] = event.economic_loss_streak_before;
            item["economic_health_pressure"] = event.economic_health_pressure;
            item["economic_stage"] = event.economic_stage;
            item["strategic_coherence_contract_id"] = event.strategic_coherence_contract_id;
            item["strategic_coherence_contract_version"] = event.strategic_coherence_contract_version;
            item["strategic_coherence_evidence_available"] = event.strategic_coherence_evidence_available;
            item["strategic_traits_before"] = event.strategic_traits_before;
            item["strategic_traits_after"] = event.strategic_traits_after;
            item["strategic_board_changed"] = event.strategic_board_changed;
            item["strategic_unproductive_pivot_confirmed"] = event.strategic_unproductive_pivot_confirmed;
            item["strategic_nonviable_persistence_confirmed"] = event.strategic_nonviable_persistence_confirmed;
            item["strategic_gold_before"] = event.strategic_gold_before;
            item["strategic_gold_after"] = event.strategic_gold_after;
            item["strategic_level_before"] = event.strategic_level_before;
            item["strategic_level_after"] = event.strategic_level_after;
            item["strategic_hp_before"] = event.strategic_hp_before;
            item["strategic_hp_after"] = event.strategic_hp_after;
            item["strategic_stage"] = event.strategic_stage;
            item["strategic_equipped_item_count"] = event.strategic_equipped_item_count;
            item["strategic_upgraded_unit_count"] = event.strategic_upgraded_unit_count;
            item["strategic_actionable_trait_alternatives_before"] = event.strategic_actionable_trait_alternatives_before;
            item["strategic_actionable_trait_alternatives_after"] = event.strategic_actionable_trait_alternatives_after;
            item["strategic_coherence_continuity"] = event.strategic_coherence_continuity;
            item["strategic_coherence_justified_pivot"] = event.strategic_coherence_justified_pivot;
            item["strategic_coherence_unproductive_pivot"] = event.strategic_coherence_unproductive_pivot;
            item["strategic_coherence_nonviable_persistence"] = event.strategic_coherence_nonviable_persistence;
            item["strategic_coherence_reward"] = event.strategic_coherence_reward;
            item["opportunity_cost_contract_id"] = event.opportunity_cost_contract_id;
            item["opportunity_cost_contract_version"] = event.opportunity_cost_contract_version;
            item["opportunity_cost_evidence_available"] = event.opportunity_cost_evidence_available;
            item["opportunity_cost_selected_champion_id"] = event.opportunity_cost_selected_champion_id;
            item["opportunity_cost_selected_shop_slot"] = event.opportunity_cost_selected_shop_slot;
            item["opportunity_cost_forgone_champion_id"] = event.opportunity_cost_forgone_champion_id;
            item["opportunity_cost_forgone_shop_slot"] = event.opportunity_cost_forgone_shop_slot;
            item["opportunity_cost_alternatives_considered"] = event.opportunity_cost_alternatives_considered;
            item["opportunity_cost_selected_value"] = event.opportunity_cost_selected_value;
            item["opportunity_cost_forgone_value"] = event.opportunity_cost_forgone_value;
            item["opportunity_cost_margin"] = event.opportunity_cost_margin;
            item["opportunity_cost_reward"] = event.opportunity_cost_reward;
            item["acquisition_reward_contract_id"] = event.acquisition_reward_contract_id;
            item["acquisition_reward_contract_version"] = event.acquisition_reward_contract_version;
            item["acquisition_reward_evidence_available"] = event.acquisition_reward_evidence_available;
            item["acquisition_reward_champion_id"] = event.acquisition_reward_champion_id;
            item["acquisition_reward_shop_slot"] = event.acquisition_reward_shop_slot;
            item["acquisition_reward_selected_copy_value"] = event.acquisition_reward_selected_copy_value;
            item["acquisition_reward_composition_fit"] = event.acquisition_reward_composition_fit;
            item["acquisition_reward_intent_fit"] = event.acquisition_reward_intent_fit;
            item["acquisition_reward_board_contribution"] = event.acquisition_reward_board_contribution;
            item["acquisition_reward_synergy_contribution"] = event.acquisition_reward_synergy_contribution;
            item["acquisition_reward_effective_value"] = event.acquisition_reward_effective_value;
            item["acquisition_reward"] = event.acquisition_reward;
            item["acquisition_unit_relation"] = event.acquisition_unit_relation;
            item["purchase_rolled_back"] = event.purchase_rolled_back;
            item["purchase_attempted_cost"] = event.purchase_attempted_cost;
            item["purchase_refund"] = event.purchase_refund;
            item["unit_progression_contract_id"] = event.unit_progression_contract_id;
            item["unit_progression_contract_version"] = event.unit_progression_contract_version;
            item["unit_progression_evidence_available"] = event.unit_progression_evidence_available;
            item["unit_progression_champion_id"] = event.unit_progression_champion_id;
            item["unit_progression_copies_before_by_star"] = py::cast(event.unit_progression_copies_before_by_star);
            item["unit_progression_copies_after_by_star"] = py::cast(event.unit_progression_copies_after_by_star);
            item["unit_progression_progress_before"] = event.unit_progression_progress_before;
            item["unit_progression_progress_after"] = event.unit_progression_progress_after;
            item["unit_progression_progress_delta"] = event.unit_progression_progress_delta;
            item["unit_progression_pair_formed"] = event.unit_progression_pair_formed;
            item["unit_progression_pair_broken"] = event.unit_progression_pair_broken;
            item["unit_progression_upgrade_completed"] = event.unit_progression_upgrade_completed;
            item["unit_progression_upgraded_unit_removed"] = event.unit_progression_upgraded_unit_removed;
            item["unit_progression_sale_restricted"] = event.unit_progression_sale_restricted;
            item["unit_progression_bench_capacity_relieved"] = event.unit_progression_bench_capacity_relieved;
            item["unit_progression_sale_context_multiplier"] = event.unit_progression_sale_context_multiplier;
            item["unit_progression_reward"] = event.unit_progression_reward;
            action_outcome_events.append(std::move(item));
        }
        result["action_outcome_events"] = std::move(action_outcome_events);
        py::list temporal_events;
        for (const auto& event : step.temporal_events) {
            py::dict row;
            row["contract_id"] = event.contract_id;
            row["contract_version"] = event.contract_version;
            row["event_id"] = event.event_id;
            row["event_type"] = event.event_type;
            row["scope"] = event.scope;
            row["engine_instance_id"] = event.engine_instance_id;
            row["episode_id"] = event.episode_id;
            row["global_sequence"] = event.global_sequence;
            row["player_sequence"] = event.player_sequence;
            row["player_id"] = event.player_id;
            row["round"] = event.round;
            row["stage"] = event.stage;
            row["causal_event_id"] = event.causal_event_id;
            row["source_player_decision_sequence"] = event.source_player_decision_sequence;
            row["observed_player_decision_sequence"] = event.observed_player_decision_sequence;
            row["fact_source"] = event.fact_source;
            row["transition_kind"] = event.transition_kind;
            row["identity_before"] = event.identity_before;
            row["identity_after"] = event.identity_after;
            row["unit_uuid"] = event.unit_uuid;
            row["related_unit_uuid"] = event.related_unit_uuid;
            row["resource"] = event.resource;
            row["delta"] = event.delta;
            row["value_before"] = event.value_before;
            row["value_after"] = event.value_after;
            row["delayed"] = event.delayed;
            temporal_events.append(std::move(row));
        }
        result["temporal_events"] = std::move(temporal_events);
    
        // Aggregate batches retain only the compact Rollout sidecar. The full
        // ActionContext is assembled when an inspection/wrapper consumer asks for it.
        if (include_full_action_context)
            result["action_context"] = action_context_from_step_result(result);
    
        // Compact factual sidecar is produced at the native boundary so terminal
        // auto-reset never rebuilds rollout provenance in Python.
        py::dict rollout_action_context;
        rollout_action_context["contract_id"] = result["action_context_contract_id"];
        rollout_action_context["contract_version"] = result["action_context_contract_version"];
        rollout_action_context["engine_instance_id"] = result["engine_instance_id"];
        rollout_action_context["episode_id"] = result["episode_id"];
        rollout_action_context["decision_sequence"] = result["decision_sequence"];
        rollout_action_context["player_decision_sequences"] = result["player_decision_sequences"];
        rollout_action_context["round"] = result["round"];
        rollout_action_context["combat_reward_round"] = result["combat_reward_round"];
        rollout_action_context["temporal_history_complete"] = result["temporal_history_complete"];
        rollout_action_context["action_mask_contract_id"] = result["action_mask_contract_id"];
        rollout_action_context["action_mask_contract_version"] = result["action_mask_contract_version"];
        rollout_action_context["action_mask_layout"] = result["action_mask_layout"];
        rollout_action_context["action_traces"] = result["action_traces"];
        rollout_action_context["action_outcome_events"] = result["action_outcome_events"];
        rollout_action_context["temporal_events"] = result["temporal_events"];
        result["rollout_action_context"] = std::move(rollout_action_context);
    
    }

    if (include_inspection_context)
        result["events"] = step.events;

    return result;
}


py::dict public_state_to_dict(const tft::PublicState& state) {
    py::dict result;

    result["stage"] = state.stage;
    result["round"] = state.round;
    result["round_index"] = state.round_index;
    result["finished"] = state.finished;

    result["winner_id"] = state.winner_id.has_value()
        ? py::cast(*state.winner_id)
        : py::none();

    result["ranking"] = state.ranking;

    py::list alive_players;
    for (const auto player_id : state.alive_players) {
        alive_players.append(player_id);
    }
    result["alive_players"] = std::move(alive_players);

    result["players"] = player_info_to_list(state.players);

    return result;
}


void accumulate_anti_loop_metrics(
    tft::AntiLoopMetrics& total,
    const tft::AntiLoopMetrics& value
) {
    total.execution_attempts += value.execution_attempts;
    total.execution_blocks += value.execution_blocks;
    total.blocked_reverse += value.blocked_reverse;
    total.blocked_oscillation += value.blocked_oscillation;
    total.blocked_explicit += value.blocked_explicit;
    total.blocked_bench_board_loop += value.blocked_bench_board_loop;
    total.blocked_cycle += value.blocked_cycle;
    total.board_moves_executed += value.board_moves_executed;
    total.bench_to_board_executed += value.bench_to_board_executed;
    total.mask_board_move_candidates += value.mask_board_move_candidates;
    total.mask_board_move_valid += value.mask_board_move_valid;
    total.mask_board_move_blocked_anti_loop += value.mask_board_move_blocked_anti_loop;
    total.mask_board_move_blocked_seen_state += value.mask_board_move_blocked_seen_state;
    total.mask_bench_move_candidates += value.mask_bench_move_candidates;
    total.mask_bench_move_valid += value.mask_bench_move_valid;
    total.mask_bench_move_blocked_anti_loop += value.mask_bench_move_blocked_anti_loop;
    total.mask_bench_move_blocked_seen_state += value.mask_bench_move_blocked_seen_state;
    total.mask_blocked_reverse += value.mask_blocked_reverse;
    total.mask_blocked_oscillation += value.mask_blocked_oscillation;
    total.mask_blocked_explicit += value.mask_blocked_explicit;
    total.mask_blocked_bench_board_loop += value.mask_blocked_bench_board_loop;
    total.mask_blocked_cycle += value.mask_blocked_cycle;
}


py::dict anti_loop_to_dict(
    const std::array<
        tft::AntiLoopMetrics,
        tft::kPlayersPerLobby
    >& metrics
) {
    py::dict result;

    std::uint64_t execution_attempts = 0;
    std::uint64_t execution_blocks = 0;
    std::uint64_t blocked_reverse = 0;
    std::uint64_t blocked_oscillation = 0;
    std::uint64_t blocked_explicit = 0;
    std::uint64_t blocked_bench_board_loop = 0;
    std::uint64_t blocked_cycle = 0;
    std::uint64_t board_moves_executed = 0;
    std::uint64_t bench_to_board_executed = 0;
    std::uint64_t mask_board_move_candidates = 0;
    std::uint64_t mask_board_move_valid = 0;
    std::uint64_t mask_board_move_blocked_anti_loop = 0;
    std::uint64_t mask_board_move_blocked_seen_state = 0;
    std::uint64_t mask_bench_move_candidates = 0;
    std::uint64_t mask_bench_move_valid = 0;
    std::uint64_t mask_bench_move_blocked_anti_loop = 0;
    std::uint64_t mask_bench_move_blocked_seen_state = 0;
    std::uint64_t mask_blocked_reverse = 0;
    std::uint64_t mask_blocked_oscillation = 0;
    std::uint64_t mask_blocked_explicit = 0;
    std::uint64_t mask_blocked_bench_board_loop = 0;
    std::uint64_t mask_blocked_cycle = 0;

    for (const auto& metric : metrics) {
        execution_attempts += metric.execution_attempts;
        execution_blocks += metric.execution_blocks;
        blocked_reverse += metric.blocked_reverse;
        blocked_oscillation += metric.blocked_oscillation;
        blocked_explicit += metric.blocked_explicit;
        blocked_bench_board_loop += metric.blocked_bench_board_loop;
        blocked_cycle += metric.blocked_cycle;
        board_moves_executed += metric.board_moves_executed;
        bench_to_board_executed += metric.bench_to_board_executed;
        mask_board_move_candidates += metric.mask_board_move_candidates;
        mask_board_move_valid += metric.mask_board_move_valid;
        mask_board_move_blocked_anti_loop += metric.mask_board_move_blocked_anti_loop;
        mask_board_move_blocked_seen_state += metric.mask_board_move_blocked_seen_state;
        mask_bench_move_candidates += metric.mask_bench_move_candidates;
        mask_bench_move_valid += metric.mask_bench_move_valid;
        mask_bench_move_blocked_anti_loop += metric.mask_bench_move_blocked_anti_loop;
        mask_bench_move_blocked_seen_state += metric.mask_bench_move_blocked_seen_state;
        mask_blocked_reverse += metric.mask_blocked_reverse;
        mask_blocked_oscillation += metric.mask_blocked_oscillation;
        mask_blocked_explicit += metric.mask_blocked_explicit;
        mask_blocked_bench_board_loop += metric.mask_blocked_bench_board_loop;
        mask_blocked_cycle += metric.mask_blocked_cycle;
    }

    result["execution_attempts"] = execution_attempts;
    result["execution_blocks"] = execution_blocks;
    result["blocked_reverse"] = blocked_reverse;
    result["blocked_oscillation"] = blocked_oscillation;
    result["blocked_explicit"] = blocked_explicit;
    result["blocked_bench_board_loop"] = blocked_bench_board_loop;
    result["blocked_cycle"] = blocked_cycle;
    result["board_moves_executed"] = board_moves_executed;
    result["bench_to_board_executed"] = bench_to_board_executed;
    result["mask_board_move_candidates"] = mask_board_move_candidates;
    result["mask_board_move_valid"] = mask_board_move_valid;
    result["mask_board_move_blocked_anti_loop"] = mask_board_move_blocked_anti_loop;
    result["mask_board_move_blocked_seen_state"] = mask_board_move_blocked_seen_state;
    result["mask_bench_move_candidates"] = mask_bench_move_candidates;
    result["mask_bench_move_valid"] = mask_bench_move_valid;
    result["mask_bench_move_blocked_anti_loop"] = mask_bench_move_blocked_anti_loop;
    result["mask_bench_move_blocked_seen_state"] = mask_bench_move_blocked_seen_state;
    result["mask_blocked_reverse"] = mask_blocked_reverse;
    result["mask_blocked_oscillation"] = mask_blocked_oscillation;
    result["mask_blocked_explicit"] = mask_blocked_explicit;
    result["mask_blocked_bench_board_loop"] = mask_blocked_bench_board_loop;
    result["mask_blocked_cycle"] = mask_blocked_cycle;

    return result;
}




// Versioned aggregate transport. Full inspection context is captured only when
// requested; PPO batches retain compact rollout records and semantic carriers
// without allocating or pinning a complete audit snapshot.

struct NativeDecisionIdentity {
    std::string engine_instance_id;
    std::uint64_t episode_id{0};
    std::uint64_t snapshot_sequence{0};
    std::size_t player_count{0};
};

class NativeDecisionIdentityBatch {
public:
    explicit NativeDecisionIdentityBatch(std::vector<NativeDecisionIdentity> rows)
        : rows_(std::move(rows)) {}
    std::size_t size() const noexcept { return rows_.size(); }
    const NativeDecisionIdentity& at(py::ssize_t index) const {
        if (index < 0) index += static_cast<py::ssize_t>(rows_.size());
        if (index < 0 || index >= static_cast<py::ssize_t>(rows_.size()))
            throw py::index_error("lobby index fora do NativeDecisionIdentityBatch.");
        return rows_[static_cast<std::size_t>(index)];
    }
private:
    std::vector<NativeDecisionIdentity> rows_;
};

class NativeRolloutActionContextBatch {
public:
    static constexpr std::size_t kPlayers = tft::kPlayersPerLobby;
    struct LobbyOffsets {
        std::string engine_instance_id;
        std::uint64_t episode_id{0}, decision_sequence{0};
        std::array<std::uint64_t, kPlayers> player_decision_sequences{};
        std::uint32_t round{0}, combat_reward_round{0}, stage{1};
        bool temporal_history_complete{true};
        std::size_t trace_offset{0}, trace_count{0};
        std::size_t outcome_offset{0}, outcome_count{0};
        std::size_t temporal_offset{0}, temporal_count{0};
    };
    void append(tft::StepResult& step) {
        // Appending changes the packed ranges and invalidates any cached check.
        validated_ = false;
        LobbyOffsets row;
        row.engine_instance_id = step.engine_instance_id;
        row.episode_id = step.episode_id;
        row.decision_sequence = step.decision_sequence;
        row.player_decision_sequences = step.player_decision_sequences;
        row.round = step.round; row.combat_reward_round = step.combat_reward_round; row.stage = step.stage;
        row.temporal_history_complete = step.temporal_history_complete;
        row.trace_offset = traces_.size(); row.trace_count = step.action_traces.size();
        for (auto& e : step.action_traces) traces_.push_back(std::move(e));
        row.outcome_offset = outcomes_.size(); row.outcome_count = step.action_outcome_events.size();
        for (auto& e : step.action_outcome_events) outcomes_.push_back(std::move(e));
        row.temporal_offset = temporal_events_.size(); row.temporal_count = step.temporal_events.size();
        for (auto& e : step.temporal_events) temporal_events_.push_back(std::move(e));
        lobbies_.push_back(std::move(row));
    }
    std::size_t size() const noexcept { return lobbies_.size(); }
    std::size_t trace_count(std::size_t i) const { return at(i).trace_count; }
    std::size_t outcome_count(std::size_t i) const { return at(i).outcome_count; }
    std::size_t temporal_count(std::size_t i) const { return at(i).temporal_count; }
    const std::string& engine_instance_id(std::size_t i) const { return at(i).engine_instance_id; }
    std::uint64_t episode_id(std::size_t i) const { return at(i).episode_id; }
    std::uint32_t round(std::size_t i) const { return at(i).round; }
    std::uint32_t combat_reward_round(std::size_t i) const { return at(i).combat_reward_round; }
    bool temporal_history_complete(std::size_t i) const { return at(i).temporal_history_complete; }
    void validate_for_rollout() const {
        // The carrier is immutable after NativeDecisionBatch construction and
        // exposes no Python mutation API. Validate its packed contract once;
        // later consumers can rely on this cached validation result.
        if (validated_) return;
        if (lobbies_.empty()) throw std::runtime_error("Native rollout event carrier cannot be empty.");
        std::size_t expected_trace_offset = 0;
        std::size_t expected_outcome_offset = 0;
        std::size_t expected_temporal_offset = 0;
        for (const auto& row : lobbies_) {
            // Offsets are a packed partition, not arbitrary slices. Subtraction
            // checks avoid size_t overflow before any vector indexing occurs.
            if (row.engine_instance_id.empty() || row.decision_sequence == 0
                || row.trace_count != kPlayers || row.outcome_count != kPlayers
                || row.trace_offset != expected_trace_offset
                || row.outcome_offset != expected_outcome_offset
                || row.temporal_offset != expected_temporal_offset
                || row.trace_offset > traces_.size()
                || row.trace_count > traces_.size() - row.trace_offset
                || row.outcome_offset > outcomes_.size()
                || row.outcome_count > outcomes_.size() - row.outcome_offset
                || row.temporal_offset > temporal_events_.size()
                || row.temporal_count > temporal_events_.size() - row.temporal_offset)
                throw std::runtime_error("Native rollout event carrier has invalid identity, counts or offsets.");

            expected_trace_offset += row.trace_count;
            expected_outcome_offset += row.outcome_count;
            expected_temporal_offset += row.temporal_count;

            std::array<bool, kPlayers> outcome_players{};
            std::unordered_set<std::string> action_ids, temporal_ids;
            for (std::size_t i = 0; i < row.trace_count; ++i) {
                const auto& trace = traces_[row.trace_offset + i];
                // StepResult stores traces in player-index order and outcome
                // correlation below relies on that exact positional contract.
                if (trace.player_id != static_cast<std::int32_t>(i))
                    throw std::runtime_error("Native rollout action trace identity/order is invalid.");
            }
            for (std::size_t i = 0; i < row.outcome_count; ++i) {
                const auto& e = outcomes_[row.outcome_offset + i];
                if (e.contract_id != "tft.engine.action-outcome-event" || e.contract_version != 1
                    || e.engine_instance_id != row.engine_instance_id || e.episode_id != row.episode_id
                    || e.player_id != static_cast<std::int32_t>(i))
                    throw std::runtime_error("Native rollout action outcome identity/contract is invalid.");
                const auto player = static_cast<std::size_t>(e.player_id);
                if (outcome_players[player])
                    throw std::runtime_error("Native rollout action outcome identity/contract is invalid.");
                const auto expected_id = row.engine_instance_id + "/episode/" + std::to_string(row.episode_id)
                    + "/decision/" + std::to_string(e.source_player_decision_sequence)
                    + "/player/" + std::to_string(e.player_id) + "/action";
                const auto& trace = traces_[row.trace_offset + player];
                const std::string expected_status = e.handler_applied ? "applied" :
                    (e.status_reason == "player_eliminated" ? "not_processed" :
                     (e.affected_unit_uuids.empty() ? "no_effect" : "partial"));
                const auto expected_efficiency_reward = e.action_efficiency_prior_repeats < 2
                    ? 0.0
                    : -0.002 * static_cast<double>(
                        std::min<std::uint32_t>(e.action_efficiency_prior_repeats - 1, 3));
                const bool efficiency_contract_valid =
                    e.action_efficiency_contract_id == "tft.ppo.action-efficiency"
                    && e.action_efficiency_contract_version == 1
                    && std::isfinite(e.action_efficiency_reward)
                    && e.action_efficiency_reward >= -0.006
                    && e.action_efficiency_reward <= 0.0
                    && e.action_efficiency_prior_repeats <= 8
                    && (e.action_efficiency_evidence_available
                        ? (e.execution_status == "no_effect" && !e.handler_applied
                            && e.action_type != 6 && e.mask_permitted && e.preflight_accepted
                            && e.status_reason != "anti_loop_blocked"
                            && e.status_reason != "board_capacity_limit"
                            && e.status_reason != "action_mask_blocked"
                            && e.status_reason != "preflight_rejected"
                            && e.status_reason != "invalid_action"
                            && e.status_reason != "player_eliminated"
                            && e.action_efficiency_prior_repeats >= 2
                            && std::abs(e.action_efficiency_reward - expected_efficiency_reward) <= 1e-9)
                        : std::abs(e.action_efficiency_reward) <= 1e-12);
                const auto progression_equivalent = [](const auto& counts) {
                    return static_cast<double>(counts[1]) +
                        3.0 * static_cast<double>(counts[2]) +
                        9.0 * static_cast<double>(counts[3]);
                };
                bool progression_counts_valid = e.unit_progression_copies_before_by_star[0] == 0
                    && e.unit_progression_copies_after_by_star[0] == 0;
                for (std::size_t star = 1; star <= 3; ++star) {
                    progression_counts_valid = progression_counts_valid
                        && e.unit_progression_copies_before_by_star[star] >= 0
                        && e.unit_progression_copies_before_by_star[star] <= 99
                        && e.unit_progression_copies_after_by_star[star] >= 0
                        && e.unit_progression_copies_after_by_star[star] <= 99;
                }
                const auto& progression_before = e.unit_progression_copies_before_by_star;
                const auto& progression_after = e.unit_progression_copies_after_by_star;
                const bool expected_pair_formed =
                    (progression_before[1] % 3 == 1 && progression_after[1] % 3 == 2)
                    || (progression_before[2] % 3 == 1 && progression_after[2] % 3 == 2);
                const bool expected_pair_broken =
                    (progression_before[1] % 3 == 2 && progression_after[1] % 3 == 1)
                    || (progression_before[2] % 3 == 2 && progression_after[2] % 3 == 1);
                const bool expected_upgrade = progression_after[2] > progression_before[2]
                    || progression_after[3] > progression_before[3];
                const bool expected_upgraded_removed =
                    progression_after[2] < progression_before[2]
                    || progression_after[3] < progression_before[3];
                double expected_progression_reward = 0.0;
                if (e.action_type == 5) {
                    double severity = expected_pair_broken ? 1.0 : 0.0;
                    if (progression_after[2] < progression_before[2]) severity += 1.5;
                    if (progression_after[3] < progression_before[3]) severity += 2.0;
                    if (severity > 0.0)
                        expected_progression_reward = -0.002 * severity
                            * e.unit_progression_sale_context_multiplier
                            * (e.unit_progression_sale_restricted ? 1.5 : 1.0);
                    if (e.unit_progression_bench_capacity_relieved)
                        expected_progression_reward += 0.001;
                    expected_progression_reward = std::clamp(expected_progression_reward, -0.01, 0.004);
                }
                const bool purchase_transaction_valid =
                    e.acquisition_unit_relation >= -1 && e.acquisition_unit_relation <= 6 &&
                    e.purchase_attempted_cost >= 0 && e.purchase_refund >= 0 &&
                    (e.purchase_rolled_back
                        ? (e.action_type == 0 && !e.handler_applied &&
                            e.purchase_attempted_cost > 0 &&
                            e.purchase_refund == e.purchase_attempted_cost &&
                            e.gold_before == e.gold_after && e.action_cost == 0 &&
                            e.status_reason == "purchase_rolled_back")
                        : (e.action_type == 0
                            ? (e.handler_applied
                                ? (e.purchase_attempted_cost > 0 && e.purchase_refund == 0 &&
                                    e.action_cost == e.purchase_attempted_cost &&
                                    e.gold_before - e.gold_after == e.action_cost)
                                : (e.purchase_attempted_cost >= e.purchase_refund &&
                                    e.action_cost == e.purchase_attempted_cost - e.purchase_refund &&
                                    e.gold_before - e.gold_after == e.action_cost &&
                                    !(e.purchase_attempted_cost > 0 &&
                                      e.purchase_refund == e.purchase_attempted_cost &&
                                      e.action_cost == 0)))
                            : (e.purchase_attempted_cost == 0 && e.purchase_refund == 0)));
                const bool progression_contract_valid =
                    purchase_transaction_valid &&
                    e.unit_progression_contract_id == "tft.ppo.unit-progression-native"
                    && e.unit_progression_contract_version == 1
                    && std::isfinite(e.unit_progression_progress_before)
                    && std::isfinite(e.unit_progression_progress_after)
                    && std::isfinite(e.unit_progression_progress_delta)
                    && std::isfinite(e.unit_progression_sale_context_multiplier)
                    && std::isfinite(e.unit_progression_reward)
                    && e.unit_progression_sale_context_multiplier >= 0.5
                    && e.unit_progression_sale_context_multiplier <= 1.5
                    && e.unit_progression_reward >= -0.01
                    && e.unit_progression_reward <= 0.004
                    && progression_counts_valid
                    && (e.unit_progression_evidence_available
                        ? (e.handler_applied && (e.action_type == 0 || e.action_type == 5)
                            && (!e.unit_progression_bench_capacity_relieved || e.action_type == 5)
                            && e.unit_progression_champion_id >= 0
                            && std::abs(e.unit_progression_progress_before -
                                progression_equivalent(progression_before) / 9.0) <= 1e-6
                            && std::abs(e.unit_progression_progress_after -
                                progression_equivalent(progression_after) / 9.0) <= 1e-6
                            && std::abs(e.unit_progression_progress_delta -
                                (e.unit_progression_progress_after - e.unit_progression_progress_before)) <= 1e-6
                            && e.unit_progression_pair_formed == expected_pair_formed
                            && e.unit_progression_pair_broken == expected_pair_broken
                            && e.unit_progression_upgrade_completed == expected_upgrade
                            && e.unit_progression_upgraded_unit_removed == expected_upgraded_removed
                            && std::abs(e.unit_progression_reward - expected_progression_reward) <= 1e-6)
                        : (e.unit_progression_champion_id == -1
                            && e.unit_progression_copies_before_by_star == std::array<std::int32_t, 4>{}
                            && e.unit_progression_copies_after_by_star == std::array<std::int32_t, 4>{}
                            && std::abs(e.unit_progression_progress_before) <= 1e-12
                            && std::abs(e.unit_progression_progress_after) <= 1e-12
                            && std::abs(e.unit_progression_progress_delta) <= 1e-12
                            && !e.unit_progression_pair_formed && !e.unit_progression_pair_broken
                            && !e.unit_progression_upgrade_completed && !e.unit_progression_upgraded_unit_removed
                            && !e.unit_progression_sale_restricted
                            && !e.unit_progression_bench_capacity_relieved
                            && std::abs(e.unit_progression_sale_context_multiplier - 1.0) <= 1e-12
                            && std::abs(e.unit_progression_reward) <= 1e-12));
                if (e.source_player_decision_sequence >= e.outcome_player_decision_sequence
                    || e.outcome_player_decision_sequence != row.player_decision_sequences[player]
                    || e.event_id != expected_id || !e.preflight_accepted || !e.decision_advanced
                    || e.normalized_action != e.requested_action || e.requested_action != trace.requested_action
                    || e.effective_action != trace.effective_action || e.handler_applied != trace.handler_applied
                    || e.status_reason.empty() || e.execution_status != expected_status
                    || !efficiency_contract_valid || !progression_contract_valid
                    || !action_ids.insert(e.event_id).second)
                    throw std::runtime_error("Native rollout action outcome provenance is misaligned.");
                outcome_players[player] = true;
            }
            std::uint64_t previous_sequence = 0;
            for (std::size_t i = 0; i < row.temporal_count; ++i) {
                const auto& e = temporal_events_[row.temporal_offset + i];
                if (e.contract_id != "tft.engine.temporal-event" || e.contract_version != 1
                    || e.engine_instance_id != row.engine_instance_id || e.episode_id != row.episode_id
                    || e.event_id.empty() || e.global_sequence <= previous_sequence
                    || !temporal_ids.insert(e.event_id).second)
                    throw std::runtime_error("Native rollout temporal event identity/order is invalid.");
                previous_sequence = e.global_sequence;
                if (e.delayed && !e.causal_event_id.empty()
                    && e.source_player_decision_sequence >= e.observed_player_decision_sequence)
                    throw std::runtime_error("Native rollout delayed temporal causality is invalid.");
            }
            for (const auto& id : action_ids)
                if (!temporal_ids.count(id))
                    throw std::runtime_error("Native rollout temporal history omits an action outcome.");
        }
        if (expected_trace_offset != traces_.size()
            || expected_outcome_offset != outcomes_.size()
            || expected_temporal_offset != temporal_events_.size())
            throw std::runtime_error("Native rollout event carrier contains unowned trailing records.");
        validated_ = true;
    }
    // Export fixed-size action facts for diagnostics and active reward evidence validation.
    // This deliberately avoids materializing traces, full temporal history or unrelated reward evidence.
    py::list action_efficiency_rows() const {
        validate_for_rollout();
        py::list batches;
        for (const auto& lobby : lobbies_) {
            py::list rows;
            for (std::size_t i = 0; i < lobby.outcome_count; ++i) {
                const auto& e = outcomes_[lobby.outcome_offset + i];
                py::tuple action(tft::kActionComponents);
                for (std::size_t j = 0; j < tft::kActionComponents; ++j)
                    action[j] = py::int_(e.effective_action[j]);
                py::tuple candidates(e.candidate_unit_uuids.size());
                for (std::size_t j = 0; j < e.candidate_unit_uuids.size(); ++j)
                    candidates[j] = py::str(e.candidate_unit_uuids[j]);
                py::tuple affected(e.affected_unit_uuids.size());
                for (std::size_t j = 0; j < e.affected_unit_uuids.size(); ++j)
                    affected[j] = py::str(e.affected_unit_uuids[j]);
                py::tuple shop_before(0), shop_after(0);
                if (e.action_type == 1) {
                    shop_before = py::tuple(tft::kShopSlots);
                    shop_after = py::tuple(tft::kShopSlots);
                    for (std::size_t j = 0; j < tft::kShopSlots; ++j) {
                        shop_before[j] = py::str(e.shop_offer_uuids_before[j]);
                        shop_after[j] = py::str(e.shop_offer_uuids_after[j]);
                    }
                }
                py::tuple row(42);
                row[0] = py::int_(e.player_id);
                row[1] = py::int_(e.source_player_decision_sequence);
                row[2] = py::str(e.event_id);
                row[3] = py::str(e.action_family);
                row[4] = py::int_(e.action_type);
                row[5] = py::str(e.execution_status);
                row[6] = py::str(e.status_reason);
                row[7] = py::bool_(e.mask_permitted);
                row[8] = py::bool_(e.preflight_accepted);
                row[9] = py::bool_(e.handler_applied);
                row[10] = py::bool_(e.decision_advanced);
                row[11] = std::move(action);
                row[12] = py::int_(e.catalog_champion_id);
                row[13] = std::move(candidates);
                row[14] = std::move(affected);
                row[15] = py::str(e.item_action_kind);
                row[16] = py::str(e.item_id);
                row[17] = py::str(e.first_component_id);
                row[18] = py::str(e.second_component_id);
                row[19] = py::int_(e.gold_before);
                row[20] = py::int_(e.gold_after);
                row[21] = py::int_(e.xp_before);
                row[22] = py::int_(e.xp_after);
                row[23] = py::int_(e.level_before);
                row[24] = py::int_(e.level_after);
                row[25] = py::int_(e.action_cost);
                row[26] = py::int_(e.sale_proceeds);
                row[27] = py::bool_(e.auto_merge);
                row[28] = py::bool_(e.strategic_board_changed);
                row[29] = std::move(shop_before);
                row[30] = std::move(shop_after);
                row[31] = py::int_(e.positioning_source_slot);
                row[32] = py::int_(e.positioning_target_slot);
                if (e.action_type == 3 || e.action_type == 4) {
                    row[33] = py::str(e.positioning_source_uuid_before);
                    row[34] = py::str(e.positioning_target_uuid_before);
                    row[35] = py::str(e.positioning_source_uuid_after);
                    row[36] = py::str(e.positioning_target_uuid_after);
                } else {
                    row[33] = py::none();
                    row[34] = py::none();
                    row[35] = py::none();
                    row[36] = py::none();
                }
                row[37] = py::str(e.action_efficiency_contract_id);
                row[38] = py::int_(e.action_efficiency_contract_version);
                row[39] = py::bool_(e.action_efficiency_evidence_available);
                row[40] = py::int_(e.action_efficiency_prior_repeats);
                row[41] = py::float_(e.action_efficiency_reward);
                rows.append(std::move(row));
            }
            py::list delayed;
            for (std::size_t i = 0; i < lobby.temporal_count; ++i) {
                const auto& e = temporal_events_[lobby.temporal_offset + i];
                if (!e.delayed || e.causal_event_id.empty()) continue;
                // Delayed action consequences are same-round native associations.
                // Exclude older retained history from the hot-path Python projection.
                if (e.round > 0 && lobby.round > e.round && lobby.round - e.round > 1) continue;
                const bool relevant =
                    e.event_type == "combat_damage" || e.event_type == "combat_attack" ||
                    e.event_type == "combat_death" || e.event_type == "economy_resolution" ||
                    e.event_type == "level_transition" || e.event_type == "pvp_result_credit" ||
                    e.event_type == "player_health_transition" || e.event_type == "player_elimination" ||
                    e.event_type == "composition_transition";
                if (!relevant) continue;
                py::tuple row(16);
                row[0] = py::str(e.event_id);
                row[1] = py::str(e.causal_event_id);
                row[2] = py::str(e.event_type);
                row[3] = py::int_(e.player_id);
                row[4] = py::int_(e.source_player_decision_sequence);
                row[5] = py::int_(e.observed_player_decision_sequence);
                row[6] = py::int_(e.round);
                row[7] = py::str(e.fact_source);
                row[8] = py::str(e.transition_kind);
                row[9] = py::str(e.unit_uuid);
                row[10] = py::str(e.related_unit_uuid);
                row[11] = py::str(e.resource);
                row[12] = py::int_(e.delta);
                row[13] = py::str(e.identity_before);
                row[14] = py::str(e.identity_after);
                row[15] = py::bool_(e.delayed);
                delayed.append(std::move(row));
            }
            batches.append(py::make_tuple(lobby.engine_instance_id, lobby.episode_id,
                                          std::move(rows), std::move(delayed),
                                          lobby.temporal_history_complete));
        }
        return batches;
    }
    py::dict to_dict(std::size_t lobby) const {
        const auto& r=at(lobby); py::dict d;
        d["contract_id"]="tft.engine.action-context"; d["contract_version"]=1;
        d["engine_instance_id"]=r.engine_instance_id; d["episode_id"]=r.episode_id;
        d["decision_sequence"]=r.decision_sequence; d["player_decision_sequences"]=r.player_decision_sequences;
        d["round"]=r.round; d["combat_reward_round"]=r.combat_reward_round; d["stage"]=r.stage;
        d["temporal_history_complete"]=r.temporal_history_complete;
        d["action_mask_contract_id"]="tft.action-masks.packed"; d["action_mask_contract_version"]=1;
        d["action_mask_layout"]="type,shop,bench_source,board_target,board_source,board_move_target,bench_move_source,bench_to_board_target,item_inventory,item_component_first,item_component_pair,item_target";
        py::list traces;
        for(std::size_t i=0;i<r.trace_count;++i){const auto& e=traces_[r.trace_offset+i];py::dict x;
            x["player_id"]=e.player_id;x["requested_action"]=e.requested_action;x["effective_action"]=e.effective_action;
            x["handler_applied"]=e.handler_applied;x["status_reason"]=e.status_reason;traces.append(std::move(x));}
        d["action_traces"]=std::move(traces);
        py::list outcomes;
        for(std::size_t i=0;i<r.outcome_count;++i){const auto& e=outcomes_[r.outcome_offset+i];py::dict x;
            x["contract_id"]=e.contract_id;x["contract_version"]=e.contract_version;x["event_id"]=e.event_id;
            x["engine_instance_id"]=e.engine_instance_id;x["episode_id"]=e.episode_id;x["player_id"]=e.player_id;
            x["source_player_decision_sequence"]=e.source_player_decision_sequence;
            x["outcome_player_decision_sequence"]=e.outcome_player_decision_sequence;x["event_sequence"]=e.event_sequence;
            x["action_type"]=e.action_type;x["action_family"]=e.action_family;x["requested_action"]=e.requested_action;
            x["normalized_action"]=e.normalized_action;x["effective_action"]=e.effective_action;
            x["mask_permitted"]=e.mask_permitted;x["preflight_accepted"]=e.preflight_accepted;
            x["handler_applied"]=e.handler_applied;x["decision_advanced"]=e.decision_advanced;
            x["execution_status"]=e.execution_status;x["status_reason"]=e.status_reason;x["status_detail"]=e.status_detail;
            x["action_efficiency_contract_id"]=e.action_efficiency_contract_id;
            x["action_efficiency_contract_version"]=e.action_efficiency_contract_version;
            x["action_efficiency_evidence_available"]=e.action_efficiency_evidence_available;
            x["action_efficiency_prior_repeats"]=e.action_efficiency_prior_repeats;
            x["action_efficiency_reward"]=e.action_efficiency_reward;
            x["candidate_unit_uuids"]=e.candidate_unit_uuids;x["affected_unit_uuids"]=e.affected_unit_uuids;
            x["catalog_champion_id"]=e.catalog_champion_id;x["item_action_kind"]=e.item_action_kind;x["item_id"]=e.item_id;
            x["item_assignment_contract_id"]=e.item_assignment_contract_id;
            x["item_assignment_contract_version"]=e.item_assignment_contract_version;
            x["item_assignment_evidence_available"]=e.item_assignment_evidence_available;
            x["item_assignment_immediate_strength"]=e.item_assignment_immediate_strength;
            x["item_assignment_composition_fit"]=e.item_assignment_composition_fit;
            x["item_assignment_role_alignment"]=e.item_assignment_role_alignment;
            x["item_assignment_stage"]=e.item_assignment_stage;
            x["item_assignment_reward"]=e.item_assignment_reward;
            x["first_component_id"]=e.first_component_id;x["second_component_id"]=e.second_component_id;
            x["gold_before"]=e.gold_before;x["gold_after"]=e.gold_after;x["gold_delta"]=e.gold_delta;
            x["xp_before"]=e.xp_before;x["xp_after"]=e.xp_after;x["level_before"]=e.level_before;x["level_after"]=e.level_after;
            x["action_cost"]=e.action_cost;x["sale_proceeds"]=e.sale_proceeds;x["auto_merge"]=e.auto_merge;
            x["board_quality_contract_id"]=e.board_quality_contract_id;
            x["board_quality_contract_version"]=e.board_quality_contract_version;
            x["board_quality_evidence_available"]=e.board_quality_evidence_available;
            x["board_quality_score_before"]=e.board_quality_score_before;
            x["board_quality_score_after"]=e.board_quality_score_after;
            x["board_quality_shadow_reward"]=e.board_quality_shadow_reward;
            x["board_quality_action_cost"]=e.board_quality_action_cost;
            x["board_quality_stage"]=e.board_quality_stage;
            x["economic_reward_contract_id"]=e.economic_reward_contract_id;
            x["economic_reward_contract_version"]=e.economic_reward_contract_version;
            x["economic_reward_evidence_available"]=e.economic_reward_evidence_available;
            x["economic_reward"]=e.economic_reward;
            x["economic_interest_reward"]=e.economic_interest_reward;
            x["economic_xp_reward"]=e.economic_xp_reward;
            x["economic_shop_opportunity_reward"]=e.economic_shop_opportunity_reward;
            x["economic_interest_before"]=e.economic_interest_before;
            x["economic_interest_after"]=e.economic_interest_after;
            x["economic_xp_progress_before"]=e.economic_xp_progress_before;
            x["economic_xp_progress_after"]=e.economic_xp_progress_after;
            x["economic_xp_to_next_before"]=e.economic_xp_to_next_before;
            x["economic_xp_to_next_after"]=e.economic_xp_to_next_after;
            x["economic_shop_opportunity_before"]=e.economic_shop_opportunity_before;
            x["economic_shop_opportunity_after"]=e.economic_shop_opportunity_after;
            x["economic_capacity_pressure"]=e.economic_capacity_pressure;
            x["economic_board_count_before"]=e.economic_board_count_before;
            x["economic_level_before"]=e.economic_level_before;
            x["economic_bench_reserve_available"]=e.economic_bench_reserve_available;
            x["economic_hp_before"]=e.economic_hp_before;
            x["economic_win_streak_before"]=e.economic_win_streak_before;
            x["economic_loss_streak_before"]=e.economic_loss_streak_before;
            x["economic_health_pressure"]=e.economic_health_pressure;
            x["economic_stage"]=e.economic_stage;
            x["strategic_coherence_contract_id"]=e.strategic_coherence_contract_id;
            x["strategic_coherence_contract_version"]=e.strategic_coherence_contract_version;
            x["strategic_coherence_evidence_available"]=e.strategic_coherence_evidence_available;
            x["strategic_traits_before"]=e.strategic_traits_before;
            x["strategic_traits_after"]=e.strategic_traits_after;
            x["strategic_board_changed"]=e.strategic_board_changed;
            x["strategic_unproductive_pivot_confirmed"]=e.strategic_unproductive_pivot_confirmed;
            x["strategic_nonviable_persistence_confirmed"]=e.strategic_nonviable_persistence_confirmed;
            x["strategic_gold_before"]=e.strategic_gold_before;
            x["strategic_gold_after"]=e.strategic_gold_after;
            x["strategic_level_before"]=e.strategic_level_before;
            x["strategic_level_after"]=e.strategic_level_after;
            x["strategic_hp_before"]=e.strategic_hp_before;
            x["strategic_hp_after"]=e.strategic_hp_after;
            x["strategic_stage"]=e.strategic_stage;
            x["strategic_equipped_item_count"]=e.strategic_equipped_item_count;
            x["strategic_upgraded_unit_count"]=e.strategic_upgraded_unit_count;
            x["strategic_actionable_trait_alternatives_before"]=e.strategic_actionable_trait_alternatives_before;
            x["strategic_actionable_trait_alternatives_after"]=e.strategic_actionable_trait_alternatives_after;
            x["strategic_coherence_continuity"]=e.strategic_coherence_continuity;
            x["strategic_coherence_justified_pivot"]=e.strategic_coherence_justified_pivot;
            x["strategic_coherence_unproductive_pivot"]=e.strategic_coherence_unproductive_pivot;
            x["strategic_coherence_nonviable_persistence"]=e.strategic_coherence_nonviable_persistence;
            x["strategic_coherence_reward"]=e.strategic_coherence_reward;
            x["opportunity_cost_contract_id"]=e.opportunity_cost_contract_id;
            x["opportunity_cost_contract_version"]=e.opportunity_cost_contract_version;
            x["opportunity_cost_evidence_available"]=e.opportunity_cost_evidence_available;
            x["opportunity_cost_selected_champion_id"]=e.opportunity_cost_selected_champion_id;
            x["opportunity_cost_selected_shop_slot"]=e.opportunity_cost_selected_shop_slot;
            x["opportunity_cost_forgone_champion_id"]=e.opportunity_cost_forgone_champion_id;
            x["opportunity_cost_forgone_shop_slot"]=e.opportunity_cost_forgone_shop_slot;
            x["opportunity_cost_alternatives_considered"]=e.opportunity_cost_alternatives_considered;
            x["opportunity_cost_selected_value"]=e.opportunity_cost_selected_value;
            x["opportunity_cost_forgone_value"]=e.opportunity_cost_forgone_value;
            x["opportunity_cost_margin"]=e.opportunity_cost_margin;
            x["opportunity_cost_reward"]=e.opportunity_cost_reward;
            x["acquisition_reward_contract_id"]=e.acquisition_reward_contract_id;
            x["acquisition_reward_contract_version"]=e.acquisition_reward_contract_version;
            x["acquisition_reward_evidence_available"]=e.acquisition_reward_evidence_available;
            x["acquisition_reward_champion_id"]=e.acquisition_reward_champion_id;
            x["acquisition_reward_shop_slot"]=e.acquisition_reward_shop_slot;
            x["acquisition_reward_selected_copy_value"]=e.acquisition_reward_selected_copy_value;
            x["acquisition_reward_composition_fit"]=e.acquisition_reward_composition_fit;
            x["acquisition_reward_intent_fit"]=e.acquisition_reward_intent_fit;
            x["acquisition_reward_board_contribution"]=e.acquisition_reward_board_contribution;
            x["acquisition_reward_synergy_contribution"]=e.acquisition_reward_synergy_contribution;
            x["acquisition_reward_effective_value"]=e.acquisition_reward_effective_value;
            x["acquisition_reward"]=e.acquisition_reward;
            x["acquisition_unit_relation"]=e.acquisition_unit_relation;
            x["purchase_rolled_back"]=e.purchase_rolled_back;
            x["purchase_attempted_cost"]=e.purchase_attempted_cost;
            x["purchase_refund"]=e.purchase_refund;
            x["unit_progression_contract_id"]=e.unit_progression_contract_id;
            x["unit_progression_contract_version"]=e.unit_progression_contract_version;
            x["unit_progression_evidence_available"]=e.unit_progression_evidence_available;
            x["unit_progression_champion_id"]=e.unit_progression_champion_id;
            x["unit_progression_copies_before_by_star"]=py::cast(e.unit_progression_copies_before_by_star);
            x["unit_progression_copies_after_by_star"]=py::cast(e.unit_progression_copies_after_by_star);
            x["unit_progression_progress_before"]=e.unit_progression_progress_before;
            x["unit_progression_progress_after"]=e.unit_progression_progress_after;
            x["unit_progression_progress_delta"]=e.unit_progression_progress_delta;
            x["unit_progression_pair_formed"]=e.unit_progression_pair_formed;
            x["unit_progression_pair_broken"]=e.unit_progression_pair_broken;
            x["unit_progression_upgrade_completed"]=e.unit_progression_upgrade_completed;
            x["unit_progression_upgraded_unit_removed"]=e.unit_progression_upgraded_unit_removed;
            x["unit_progression_sale_restricted"]=e.unit_progression_sale_restricted;
            x["unit_progression_bench_capacity_relieved"]=e.unit_progression_bench_capacity_relieved;
            x["unit_progression_sale_context_multiplier"]=e.unit_progression_sale_context_multiplier;
            x["unit_progression_reward"]=e.unit_progression_reward;
            outcomes.append(std::move(x));}
        d["action_outcome_events"]=std::move(outcomes);
        py::list temporal;
        for(std::size_t i=0;i<r.temporal_count;++i){const auto& e=temporal_events_[r.temporal_offset+i];py::dict x;
            x["contract_id"]=e.contract_id;x["contract_version"]=e.contract_version;x["event_id"]=e.event_id;
            x["event_type"]=e.event_type;x["scope"]=e.scope;x["engine_instance_id"]=e.engine_instance_id;
            x["episode_id"]=e.episode_id;x["global_sequence"]=e.global_sequence;x["player_sequence"]=e.player_sequence;
            x["player_id"]=e.player_id;x["round"]=e.round;x["stage"]=e.stage;x["causal_event_id"]=e.causal_event_id;
            x["source_player_decision_sequence"]=e.source_player_decision_sequence;
            x["observed_player_decision_sequence"]=e.observed_player_decision_sequence;
            x["fact_source"]=e.fact_source;x["transition_kind"]=e.transition_kind;
            x["identity_before"]=e.identity_before;x["identity_after"]=e.identity_after;x["unit_uuid"]=e.unit_uuid;
            x["related_unit_uuid"]=e.related_unit_uuid;x["resource"]=e.resource;x["delta"]=e.delta;
            x["value_before"]=e.value_before;x["value_after"]=e.value_after;x["delayed"]=e.delayed;
            temporal.append(std::move(x));}
        d["temporal_events"]=std::move(temporal); return d;
    }
private:
    const LobbyOffsets& at(std::size_t i) const {
        if(i>=lobbies_.size())throw py::index_error("lobby index fora do NativeRolloutActionContextBatch.");
        return lobbies_[i];
    }
    mutable bool validated_{false};
    std::vector<LobbyOffsets> lobbies_;
    std::vector<tft::ActionExecutionTrace> traces_;
    std::vector<tft::ActionOutcomeEvent> outcomes_;
    std::vector<tft::TemporalEvent> temporal_events_;
};

class NativeDecisionBatch : public std::enable_shared_from_this<NativeDecisionBatch> {
public:
    static constexpr std::uint32_t kContractVersion = 1;
    static constexpr std::size_t kPlayers = tft::kPlayersPerLobby;

    explicit NativeDecisionBatch(std::vector<tft::ResetResult> results)
        : kind_("reset") {
        if (results.empty()) throw std::invalid_argument("NativeDecisionBatch nao pode ser vazio.");
        initialize_layout(results.size(), results.front().observation_dim);
        for (std::size_t lobby = 0; lobby < results.size(); ++lobby) {
            auto& row = results[lobby];
            validate_observation(row.observations, row.observation_dim);
            std::copy(row.observations.begin(), row.observations.end(),
                observations_.mutable_data() + lobby * kPlayers * observation_dim_);
            copy_masks(lobby, row.action_masks);
            decision_identities_.push_back(NativeDecisionIdentity{
                row.engine_instance_id, row.episode_id, row.decision_sequence, kPlayers
            });
            if (!row.native_decision_state)
                throw std::runtime_error("Reset result has no immutable native decision-state owner.");
            semantic_carriers_.emplace_back(
                row.native_decision_state, &row.native_decision_state->semantic_projection);
            if (row.native_decision_state->audit_snapshot)
                contexts_.push_back(reset_to_dict(std::move(row), false, true));
        }
        make_read_only();
    }

    explicit NativeDecisionBatch(std::vector<tft::StepResult> results)
        : kind_("step") {
        if (results.empty()) throw std::invalid_argument("NativeDecisionBatch nao pode ser vazio.");
        initialize_layout(results.size(), results.front().observation_dim);
        const auto lobby_count = static_cast<py::ssize_t>(results.size());
        rewards_ = py::array_t<float>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        action_rewards_ = py::array_t<float>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        combat_rewards_ = py::array_t<float>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        placement_rewards_ = py::array_t<float>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        dones_ = py::array_t<bool>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        lobby_done_ = py::array_t<bool>(lobby_count);
        terminal_placements_ = py::array_t<std::int32_t>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        terminal_ranking_ = py::array_t<std::int32_t>({lobby_count, static_cast<py::ssize_t>(kPlayers)});
        terminal_rounds_ = py::array_t<std::int32_t>(lobby_count);
        rollout_action_contexts_ = std::make_shared<NativeRolloutActionContextBatch>();
        std::fill(terminal_placements_.mutable_data(), terminal_placements_.mutable_data() + results.size() * kPlayers, -1);
        std::fill(terminal_ranking_.mutable_data(), terminal_ranking_.mutable_data() + results.size() * kPlayers, -1);
        std::fill(terminal_rounds_.mutable_data(), terminal_rounds_.mutable_data() + results.size(), -1);

        for (std::size_t lobby = 0; lobby < results.size(); ++lobby) {
            auto& row = results[lobby];
            validate_observation(row.observations, row.observation_dim);
            std::copy(row.observations.begin(), row.observations.end(),
                observations_.mutable_data() + lobby * kPlayers * observation_dim_);
            copy_masks(lobby, row.action_masks);
            decision_identities_.push_back(NativeDecisionIdentity{
                row.engine_instance_id, row.episode_id, row.decision_sequence, kPlayers
            });
            const auto offset = lobby * kPlayers;
            std::copy(row.rewards.begin(), row.rewards.end(), rewards_.mutable_data() + offset);
            std::copy(row.action_rewards.begin(), row.action_rewards.end(), action_rewards_.mutable_data() + offset);
            std::copy(row.combat_rewards.begin(), row.combat_rewards.end(), combat_rewards_.mutable_data() + offset);
            std::copy(row.placement_rewards.begin(), row.placement_rewards.end(), placement_rewards_.mutable_data() + offset);
            for (std::size_t player = 0; player < kPlayers; ++player)
                dones_.mutable_data()[offset + player] = row.dones[player] != 0;
            lobby_done_.mutable_data()[lobby] = row.lobby_done;
            if (row.lobby_done) {
                terminal_rounds_.mutable_data()[lobby] = static_cast<std::int32_t>(row.round);
                std::vector<std::pair<std::int32_t, std::int32_t>> ranked_players;
                ranked_players.reserve(kPlayers);
                for (const auto& player : row.players) {
                    if (!player.placement.has_value()) continue;
                    const auto player_id = player.player_id;
                    const auto placement = *player.placement;
                    if (player_id < 0 || player_id >= static_cast<std::int32_t>(kPlayers)
                        || placement < 1 || placement > static_cast<std::int32_t>(kPlayers)) {
                        throw std::runtime_error("Terminal placement fora do contrato nativo.");
                    }
                    terminal_placements_.mutable_data()[lobby * kPlayers + static_cast<std::size_t>(player_id)] = placement;
                    ranked_players.emplace_back(placement, player_id);
                }
                std::sort(ranked_players.begin(), ranked_players.end());
                if (ranked_players.size() != kPlayers)
                    throw std::runtime_error("Terminal StepResult deve conter as oito colocacoes nativas.");
                for (std::size_t rank = 0; rank < ranked_players.size(); ++rank) {
                    if (ranked_players[rank].first != static_cast<std::int32_t>(rank + 1))
                        throw std::runtime_error("Terminal placements devem formar uma permutacao de 1 a 8.");
                    terminal_ranking_.mutable_data()[lobby * kPlayers + rank] = ranked_players[rank].second;
                }
            }
            if (!row.native_decision_state)
                throw std::runtime_error("Step result has no immutable native decision-state owner.");
            const bool include_inspection_context =
                static_cast<bool>(row.native_decision_state->audit_snapshot);
            semantic_carriers_.emplace_back(
                row.native_decision_state, &row.native_decision_state->semantic_projection);
            rollout_action_contexts_->append(row);
            if (include_inspection_context) {
                py::dict context = step_to_dict(
                    std::move(row), false, false, true, true, false);
                contexts_.push_back(std::move(context));
            }
        }
        make_read_only();
    }

    NativeDecisionBatch(
        const NativeDecisionBatch& transition,
        std::vector<std::optional<tft::ResetResult>> reset_results,
        const std::vector<std::uint8_t>& terminal_rows
    ) : kind_("next_state") {
        if (transition.kind_ != "step" || reset_results.size() != transition.size()
            || terminal_rows.size() != transition.size()) {
            throw std::invalid_argument("Native next-state batch requires aligned StepResult/reset rows.");
        }
        const bool has_terminal_rows = std::any_of(
            terminal_rows.begin(), terminal_rows.end(),
            [](std::uint8_t value) { return value != 0; }
        );
        if (!has_terminal_rows) {
            // The common path is zero-copy: next-state numeric carriers are
            // the exact StepResult buffers, and immutable snapshot mappings
            // are shared rather than rebuilt.
            for (const auto& reset : reset_results) {
                if (reset.has_value())
                    throw std::invalid_argument("Nonterminal batch cannot publish a ResetResult.");
            }
            observation_dim_ = transition.observation_dim_;
            mask_width_ = transition.mask_width_;
            decision_identities_ = transition.decision_identities_;
            observations_ = transition.observations_;
            action_masks_ = transition.action_masks_;
            for (std::size_t lobby = 0; lobby < transition.size(); ++lobby) {
                semantic_carriers_.push_back(transition.semantic_carriers_[lobby]);
                if (!transition.contexts_.empty()) {
                    contexts_.push_back(transition.contexts_[lobby]);
                    snapshot_kinds_.push_back("step");
                }
            }
            make_read_only();
            return;
        }

        initialize_layout(transition.size(), transition.observation_dim_);
        const auto row_width = kPlayers * observation_dim_;
        const auto mask_row_width = kPlayers * mask_width_;
        for (std::size_t lobby = 0; lobby < transition.size(); ++lobby) {
            auto* observation_destination = observations_.mutable_data() + lobby * row_width;
            if (terminal_rows[lobby]) {
                if (!reset_results[lobby].has_value())
                    throw std::invalid_argument("Terminal lobby is missing its native ResetResult.");
                auto& reset = *reset_results[lobby];
                decision_identities_.push_back(NativeDecisionIdentity{
                    reset.engine_instance_id, reset.episode_id, reset.decision_sequence, kPlayers
                });
                validate_observation(reset.observations, reset.observation_dim);
                std::copy(reset.observations.begin(), reset.observations.end(), observation_destination);
                copy_masks(lobby, reset.action_masks);
                if (!reset.native_decision_state)
                    throw std::runtime_error("Auto-reset result has no immutable native decision-state owner.");
                semantic_carriers_.emplace_back(
                    reset.native_decision_state, &reset.native_decision_state->semantic_projection);
                if (reset.native_decision_state->audit_snapshot) {
                    contexts_.push_back(reset_to_dict(std::move(reset), false, true));
                    snapshot_kinds_.push_back("reset");
                }
            } else {
                if (reset_results[lobby].has_value())
                    throw std::invalid_argument("Nonterminal lobby cannot publish a ResetResult.");
                std::copy_n(transition.observations_.data() + lobby * row_width,
                    row_width, observation_destination);
                std::copy_n(transition.action_masks_.data() + lobby * mask_row_width,
                    mask_row_width, action_masks_.mutable_data() + lobby * mask_row_width);
                decision_identities_.push_back(transition.decision_identities_[lobby]);
                semantic_carriers_.push_back(transition.semantic_carriers_[lobby]);
                if (!transition.contexts_.empty()) {
                    contexts_.push_back(transition.contexts_[lobby]);
                    snapshot_kinds_.push_back("step");
                }
            }
        }
        make_read_only();
    }

    std::size_t size() const noexcept { return decision_identities_.size(); }
    const std::string& kind() const noexcept { return kind_; }
    std::size_t observation_dim() const noexcept { return observation_dim_; }
    std::size_t mask_width() const noexcept { return mask_width_; }
    py::array observations() const { return observations_; }
    py::array action_masks() const { return action_masks_; }
    py::array rewards() const { return rewards_; }
    py::array action_rewards() const { return action_rewards_; }
    py::array combat_rewards() const { return combat_rewards_; }
    py::array placement_rewards() const { return placement_rewards_; }
    py::array dones() const { return dones_; }
    py::array lobby_done() const { return lobby_done_; }
    py::array terminal_placements() const { return terminal_placements_; }
    py::array terminal_ranking() const { return terminal_ranking_; }
    py::array terminal_rounds() const { return terminal_rounds_; }

    std::shared_ptr<tft::NativeDecisionContext> native_context(std::size_t index) const {
        if (index >= size() || contexts_.size() != size())
            throw py::index_error("Full native audit context is unavailable for this NativeDecisionBatch.");
        if (!contexts_[index].contains("native_state_snapshot"))
            throw std::runtime_error("Full native audit context was not captured for this PPO decision batch.");
        const auto handle = py::cast<NativeAuditSnapshotHandle>(
            contexts_[index]["native_state_snapshot"]);
        return std::make_shared<tft::NativeDecisionContext>(handle.shared_snapshot());
    }

    std::shared_ptr<NativeDecisionIdentityBatch> decision_identity_batch() const {
        if (decision_identities_.size() != size())
            throw std::logic_error("Native decision identity rows are not aligned with lobby count.");
        return std::make_shared<NativeDecisionIdentityBatch>(decision_identities_);
    }

    py::dict semantic_projection(const NativeSemanticCatalog& catalog) {
        const auto& contract_hash = catalog.semantic_contract_hash();
        // A NativeDecisionBatch is immutable after construction. Keep the v8
        // projection pinned to this batch so repeated PPO/input access does not
        // re-project every player or re-hash identical semantic state.
        const auto& catalog_fingerprint = catalog.catalog_fingerprint();
        if (semantic_projection_cached_ &&
            semantic_projection_contract_hash_ == contract_hash &&
            semantic_projection_catalog_fingerprint_ == catalog_fingerprint) {
            return semantic_projection_cache_;
        }

        if (semantic_carriers_.size() != size())
            throw std::logic_error("Native semantic carrier rows are not aligned with lobby count.");
        auto projected = semantic_projection_from_native_carriers(
            semantic_carriers_.size(),
            [this](std::size_t lobby_index) -> const tft::SemanticProjectionCarrier& {
                return *semantic_carriers_[lobby_index];
            },
            catalog.entries(), contract_hash);
        semantic_projection_cache_ = projected;
        semantic_projection_contract_hash_ = contract_hash;
        semantic_projection_catalog_fingerprint_ = catalog_fingerprint;
        semantic_projection_cached_ = true;
        return projected;
    }

    py::dict terminal_snapshot(std::size_t index) const {
        if (kind_ != "step" || index >= size() || contexts_.size() != size())
            throw py::index_error("terminal snapshot index fora do NativeDecisionBatch de StepResult.");
        const auto done = lobby_done_.unchecked<1>();
        if (!done(static_cast<py::ssize_t>(index)))
            throw std::runtime_error("Requested lobby has no terminal StepResult.");
        const auto& context = contexts_[index];
        py::dict result;
        result["lobby_done"] = true;
        result["snapshot_kind"] = "step";
        result["engine_instance_id"] = context["engine_instance_id"];
        result["episode_id"] = context["episode_id"];
        result["decision_sequence"] = context["decision_sequence"];
        result["player_decision_sequences"] = context["player_decision_sequences"];
        result["round"] = context["round"];
        result["stage"] = context["stage"];
        if (context.contains("players"))
            result["players"] = context["players"];
        if (context.contains("native_state_snapshot"))
            result["native_state_snapshot"] = context["native_state_snapshot"];
        return result;
    }

    py::dict lobby_result(std::size_t index) {
        if (index >= size() || contexts_.size() != size())
            throw py::index_error("Inspection mappings are unavailable for this NativeDecisionBatch.");
        // Return a shallow copy. Python wrapper adapters may replace the
        // exposed snapshot handle with a lazy mapping; mutating the shared
        // context dictionary would corrupt the pinned native batch owner.
        py::dict result;
        for (auto item : contexts_[index]) {
            // The compact semantic carrier is an internal PPO owner. Keep it
            // pinned in the batch, but do not leak its opaque handle through
            // the public per-lobby inspection mapping.
            if (py::cast<std::string>(item.first) ==
                "native_semantic_projection_carrier") continue;
            result[item.first] = item.second;
        }
        const auto owner = py::cast(shared_from_this());
        const auto obs_offset = index * kPlayers * observation_dim_;
        const auto mask_offset = index * kPlayers * mask_width_;
        auto observation_view = py::array_t<float>(
            {static_cast<py::ssize_t>(kPlayers), static_cast<py::ssize_t>(observation_dim_)},
            {static_cast<py::ssize_t>(observation_dim_ * sizeof(float)), static_cast<py::ssize_t>(sizeof(float))},
            observations_.data() + obs_offset, owner);
        auto masks_view = py::array_t<bool>(
            {static_cast<py::ssize_t>(kPlayers), static_cast<py::ssize_t>(mask_width_)},
            {static_cast<py::ssize_t>(mask_width_ * sizeof(bool)), static_cast<py::ssize_t>(sizeof(bool))},
            action_masks_.data() + mask_offset, owner);
        observation_view.attr("setflags")(false);
        masks_view.attr("setflags")(false);
        result["observations"] = std::move(observation_view);
        result["action_masks"] = std::move(masks_view);
        py::dict snapshot_metadata;
        snapshot_metadata["engine_instance_id"] = result["engine_instance_id"];
        snapshot_metadata["episode_id"] = result["episode_id"];
        snapshot_metadata["decision_sequence"] = result["decision_sequence"];
        snapshot_metadata["player_decision_sequences"] = result["player_decision_sequences"];
        // Reset batches may expose the authoritative round only through the
        // native snapshot. Do not index optional flattened compatibility fields.
        snapshot_metadata["round"] = result.contains("round")
            ? result["round"] : py::int_(0);
        snapshot_metadata["stage"] = result.contains("stage")
            ? result["stage"] : py::int_(1);
        snapshot_metadata["snapshot_kind"] = snapshot_kinds_.empty()
            ? kind_ : snapshot_kinds_[index];
        if (result.contains("native_state_snapshot"))
            snapshot_metadata["native_state_snapshot"] = result["native_state_snapshot"];
        result["snapshot_metadata"] = std::move(snapshot_metadata);
        if (kind_ == "step") {
            const auto float_row = [&owner, index](py::array_t<float>& values) {
                return py::array_t<float>(
                    {static_cast<py::ssize_t>(kPlayers)},
                    {static_cast<py::ssize_t>(sizeof(float))},
                    values.data() + index * kPlayers, owner);
            };
            auto rewards_view = float_row(rewards_);
            auto action_rewards_view = float_row(action_rewards_);
            auto combat_rewards_view = float_row(combat_rewards_);
            auto placement_rewards_view = float_row(placement_rewards_);
            auto dones_view = py::array_t<bool>(
                {static_cast<py::ssize_t>(kPlayers)},
                {static_cast<py::ssize_t>(sizeof(bool))},
                dones_.data() + index * kPlayers, owner);
            rewards_view.attr("setflags")(false);
            action_rewards_view.attr("setflags")(false);
            combat_rewards_view.attr("setflags")(false);
            placement_rewards_view.attr("setflags")(false);
            dones_view.attr("setflags")(false);
            result["rewards"] = std::move(rewards_view);
            result["action_rewards"] = std::move(action_rewards_view);
            result["combat_rewards"] = std::move(combat_rewards_view);
            result["placement_rewards"] = std::move(placement_rewards_view);
            result["dones"] = std::move(dones_view);
        }
        if (kind_ == "step") {
            // Materialize the cold inspection mapping once, then share its
            // immutable event lists with the rollout-only envelope and the
            // compatibility top-level fields. The PPO path still consumes
            // NativeRolloutActionContextBatch directly and never calls here.
            py::dict inspection_context = action_context(index);
            py::dict rollout_context;
            for (const char* key : {
                "contract_id", "contract_version", "engine_instance_id", "episode_id",
                "decision_sequence", "player_decision_sequences", "round", "combat_reward_round", "stage",
                "temporal_history_complete",
                "action_mask_contract_id", "action_mask_contract_version", "action_mask_layout",
                "action_traces", "action_outcome_events", "temporal_events"
            }) {
                rollout_context[key] = inspection_context[key];
            }
            result["action_context"] = inspection_context;
            result["rollout_action_context"] = std::move(rollout_context);
            result["action_traces"] = inspection_context["action_traces"];
            result["action_outcome_events"] = inspection_context["action_outcome_events"];
            result["temporal_events"] = inspection_context["temporal_events"];
        }
        return result;
    }

    py::list lobby_results() {
        if (contexts_.size() != size())
            throw std::runtime_error("Per-lobby inspection mappings were not requested for this native batch.");
        py::list results;
        for (std::size_t index = 0; index < size(); ++index)
            results.append(lobby_result(index));
        return results;
    }

    py::dict action_context(std::size_t index) {
        if (index >= size())
            throw py::index_error("lobby index fora do NativeDecisionBatch.");
        if (kind_ != "step")
            throw std::runtime_error("ActionContext exige um NativeDecisionBatch de StepResult.");

        py::dict result = rollout_action_contexts_->to_dict(index);
        if (contexts_.size() == size() && contexts_[index].contains("native_state_snapshot"))
            result["native_state_snapshot"] = contexts_[index]["native_state_snapshot"];
        const auto owner = py::cast(shared_from_this());
        const auto mask_offset = index * kPlayers * mask_width_;
        auto masks_view = py::array_t<bool>(
            {static_cast<py::ssize_t>(kPlayers), static_cast<py::ssize_t>(mask_width_)},
            {static_cast<py::ssize_t>(mask_width_ * sizeof(bool)), static_cast<py::ssize_t>(sizeof(bool))},
            action_masks_.data() + mask_offset, owner);
        masks_view.attr("setflags")(false);
        result["action_masks"] = std::move(masks_view);
        return result;
    }

    py::dict rollout_action_context(std::size_t index) const {
        if (kind_ != "step" || !rollout_action_contexts_)
            throw py::index_error("lobby index fora do NativeDecisionBatch de StepResult.");
        return rollout_action_contexts_->to_dict(index);
    }

    std::shared_ptr<NativeRolloutActionContextBatch> rollout_action_context_batch() const {
        if (kind_ != "step" || !rollout_action_contexts_)
            throw std::runtime_error("Rollout action contexts require a StepResult batch.");
        return rollout_action_contexts_;
    }

    // One aggregate boundary for policy inputs and the complete auxiliary
    // decision context. Numeric carriers remain pinned views; cold-path
    // context handles retain their native snapshot ownership.
    py::dict ppo_input(const NativeSemanticCatalog& catalog) {
        py::dict result;
        result["contract_id"] = "tft.native-ppo-input";
        result["contract_version"] = 2;
        result["kind"] = kind_;
        result["observations"] = observations_;
        result["action_masks"] = action_masks_;
        result["semantic_projection"] = semantic_projection(catalog);

        // The indexed owner retains only compact per-lobby records; it does
        // not retain this batch or its full native snapshots.
        if (kind_ == "step")
            result["rollout_action_contexts"] = rollout_action_context_batch();
        // PPO receives only compact lobby identity. When audit capture is enabled,
        // immutable inspection contexts remain available on the cold path;
        // otherwise no full snapshot is allocated or pinned by this batch.
        result["decision_identities"] = decision_identity_batch();
        if (kind_ == "step") {
            result["rewards"] = rewards_;
            result["action_rewards"] = action_rewards_;
            result["combat_rewards"] = combat_rewards_;
            result["placement_rewards"] = placement_rewards_;
            result["dones"] = dones_;
            result["lobby_done"] = lobby_done_;
        }
        return result;
    }

private:
    void initialize_layout(std::size_t lobby_count, std::size_t observation_dim) {
        if (observation_dim == 0) throw std::runtime_error("observation_dim invalida no NativeDecisionBatch.");
        observation_dim_ = observation_dim;
        mask_width_ = kPackedActionMaskWidth;
        const auto count = static_cast<py::ssize_t>(lobby_count);
        observations_ = py::array_t<float>({count, static_cast<py::ssize_t>(kPlayers),
            static_cast<py::ssize_t>(observation_dim_)});
        action_masks_ = py::array_t<bool>({count, static_cast<py::ssize_t>(kPlayers),
            static_cast<py::ssize_t>(mask_width_)});
    }

    void validate_observation(const std::vector<float>& values, std::size_t dimension) const {
        if (dimension != observation_dim_ || values.size() != kPlayers * observation_dim_)
            throw std::runtime_error("Dimensoes de observations divergentes no NativeDecisionBatch.");
    }

    void copy_masks(std::size_t lobby, const std::array<PlayerActionMasks, kPlayers>& masks) {
        auto* destination = action_masks_.mutable_data() + lobby * kPlayers * mask_width_;
        for (std::size_t player = 0; player < kPlayers; ++player) {
            std::size_t offset = player * mask_width_;
            const auto& source = masks[player];
            bool* row = destination + offset;
            offset = 0;
            append_packed_mask(row, offset, source.type_mask);
            append_packed_mask(row, offset, source.shop_mask);
            append_packed_mask(row, offset, source.bench_source_mask);
            append_packed_mask(row, offset, source.board_target_mask);
            append_packed_mask(row, offset, source.board_source_mask);
            append_packed_mask(row, offset, source.board_move_target_masks);
            append_packed_mask(row, offset, source.bench_move_source_mask);
            append_packed_mask(row, offset, source.bench_to_board_target_masks);
            append_packed_mask(row, offset, source.item_inventory_mask);
            append_packed_mask(row, offset, source.item_component_first_mask);
            append_packed_mask(row, offset, source.item_component_pair_masks);
            append_packed_mask(row, offset, source.item_target_mask);
            if (offset != mask_width_)
                throw std::runtime_error("Layout compactado de action masks inconsistente.");
        }
    }

    void make_read_only() {
        observations_.attr("setflags")(false);
        action_masks_.attr("setflags")(false);
        if (kind_ == "step") {
            rewards_.attr("setflags")(false);
            action_rewards_.attr("setflags")(false);
            combat_rewards_.attr("setflags")(false);
            placement_rewards_.attr("setflags")(false);
            dones_.attr("setflags")(false);
            lobby_done_.attr("setflags")(false);
            terminal_placements_.attr("setflags")(false);
            terminal_ranking_.attr("setflags")(false);
            terminal_rounds_.attr("setflags")(false);
        }
    }

    std::string kind_;
    bool semantic_projection_cached_{false};
    std::string semantic_projection_contract_hash_;
    std::string semantic_projection_catalog_fingerprint_;
    py::dict semantic_projection_cache_;
    std::vector<py::dict> contexts_;
    std::vector<std::shared_ptr<const tft::SemanticProjectionCarrier>> semantic_carriers_;
    // Compact identity is captured from ResetResult/StepResult at publication,
    // independently of the full immutable AuditSnapshot retained for inspection.
    std::vector<NativeDecisionIdentity> decision_identities_;
    std::shared_ptr<NativeRolloutActionContextBatch> rollout_action_contexts_;
    std::vector<std::string> snapshot_kinds_;
    std::size_t observation_dim_{0};
    std::size_t mask_width_{0};
    py::array_t<float> observations_;
    py::array_t<bool> action_masks_;
    py::array_t<float> rewards_;
    py::array_t<float> action_rewards_;
    py::array_t<float> combat_rewards_;
    py::array_t<float> placement_rewards_;
    py::array_t<bool> dones_;
    py::array_t<bool> lobby_done_;
    py::array_t<std::int32_t> terminal_placements_;
    py::array_t<std::int32_t> terminal_ranking_;
    py::array_t<std::int32_t> terminal_rounds_;
};


class NativeAutoResetBatch {
public:
    NativeAutoResetBatch(std::shared_ptr<NativeDecisionBatch> transition,
        std::shared_ptr<NativeDecisionBatch> next_state)
        : transition_(std::move(transition)), next_state_(std::move(next_state)) {
        if (!transition_ || !next_state_ || transition_->kind() != "step"
            || next_state_->kind() != "next_state" || transition_->size() != next_state_->size())
            throw std::invalid_argument("NativeAutoResetBatch received incompatible carriers.");
    }
    std::size_t size() const noexcept { return transition_->size(); }
    const std::string& kind() const noexcept { return transition_->kind(); }
    std::size_t observation_dim() const noexcept { return next_state_->observation_dim(); }
    std::size_t mask_width() const noexcept { return next_state_->mask_width(); }
    py::array observations() const { return next_state_->observations(); }
    py::array action_masks() const { return next_state_->action_masks(); }
    py::array rewards() const { return transition_->rewards(); }
    py::array action_rewards() const { return transition_->action_rewards(); }
    py::array combat_rewards() const { return transition_->combat_rewards(); }
    py::array placement_rewards() const { return transition_->placement_rewards(); }
    py::array dones() const { return transition_->dones(); }
    py::array lobby_done() const { return transition_->lobby_done(); }
    py::array terminal_placements() const { return transition_->terminal_placements(); }
    py::array terminal_ranking() const { return transition_->terminal_ranking(); }
    py::array terminal_rounds() const { return transition_->terminal_rounds(); }
    std::shared_ptr<NativeDecisionBatch> transition() const { return transition_; }
    std::shared_ptr<NativeDecisionBatch> next_state() const { return next_state_; }
    py::dict semantic_projection(const NativeSemanticCatalog& catalog) {
        return next_state_->semantic_projection(catalog);
    }
    std::shared_ptr<tft::NativeDecisionContext> native_context(std::size_t lobby) const {
        return next_state_->native_context(lobby);
    }
    py::dict action_context(std::size_t lobby) { return transition_->action_context(lobby); }
    py::dict rollout_action_context(std::size_t lobby) { return transition_->rollout_action_context(lobby); }
    py::dict ppo_input(const NativeSemanticCatalog& catalog) {
        py::dict result = next_state_->ppo_input(catalog);
        result["kind"] = "step";
        result["rollout_action_contexts"] = transition_->rollout_action_context_batch();
        result["rewards"] = transition_->rewards();
        result["action_rewards"] = transition_->action_rewards();
        result["combat_rewards"] = transition_->combat_rewards();
        result["placement_rewards"] = transition_->placement_rewards();
        result["dones"] = transition_->dones();
        result["lobby_done"] = transition_->lobby_done();
        return result;
    }
    py::dict terminal_snapshot(std::size_t lobby) const {
        return transition_->terminal_snapshot(lobby);
    }
    py::dict lobby_result(std::size_t lobby) {
        py::dict result = transition_->lobby_result(lobby);
        py::dict next = next_state_->lobby_result(lobby);
        result["observations"] = next["observations"];
        result["action_masks"] = next["action_masks"];
        result["step_result_snapshot"] = result["snapshot_metadata"];
        result["next_snapshot"] = next["snapshot_metadata"];
        result.attr("pop")("snapshot_metadata");
        return result;
    }
    py::list lobby_results() {
        py::list result;
        for (std::size_t lobby = 0; lobby < size(); ++lobby) result.append(lobby_result(lobby));
        return result;
    }
private:
    std::shared_ptr<NativeDecisionBatch> transition_;
    std::shared_ptr<NativeDecisionBatch> next_state_;
};

// Native owner of independent complete-lobby Engines. Worker tasks are
// restricted to C++ Engine state; Python parsing and carrier construction stay
// on the calling thread with the GIL held.
std::size_t resolve_lobby_worker_count(std::size_t lobby_count, std::size_t requested) {
    if (lobby_count == 0) return 1;
    if (requested != 0) return std::max<std::size_t>(1, std::min({lobby_count, requested, std::size_t{64}}));
    const auto hardware = static_cast<std::size_t>(std::thread::hardware_concurrency());
    return std::max<std::size_t>(1, std::min({lobby_count, hardware == 0 ? std::size_t{1} : hardware, std::size_t{8}}));
}

class NativeLobbyBatchManager {
public:
    NativeLobbyBatchManager(std::size_t lobby_count, std::uint64_t base_seed,
        const std::string& catalog_path, const std::string& item_catalog_path,
        std::size_t worker_count = 0)
        : workers_(resolve_lobby_worker_count(lobby_count, worker_count)) {
        if (lobby_count == 0) throw std::invalid_argument("lobby_count deve ser maior que zero.");
        if (lobby_count - 1 > std::numeric_limits<std::uint64_t>::max() - base_seed)
            throw std::overflow_error("Seeds independentes excedem uint64.");
        engines_.reserve(lobby_count);
        for (std::size_t i = 0; i < lobby_count; ++i)
            engines_.push_back(std::make_unique<TFTEngine>(
                base_seed + static_cast<std::uint64_t>(i), catalog_path, item_catalog_path));
    }
    ~NativeLobbyBatchManager() { close(); }

    std::shared_ptr<NativeDecisionBatch> reset(py::object seed, bool capture_audit_snapshot = true) {
        ensure_open();
        has_reset_ = false;
        std::optional<std::uint64_t> base_seed;
        if (!seed.is_none()) {
            if (!py::isinstance<py::int_>(seed) || PyBool_Check(seed.ptr()))
                throw py::type_error("seed deve ser um inteiro nao negativo ou None.");
            try { base_seed = seed.cast<std::uint64_t>(); }
            catch (const py::cast_error&) {
                throw py::value_error("seed deve estar entre 0 e 18446744073709551615.");
            }
            if (engines_.size() - 1 > std::numeric_limits<std::uint64_t>::max() - *base_seed)
                throw py::value_error("Offsets de seed por lobby excedem uint64.");
        }
        try {
            std::vector<std::optional<tft::ResetResult>> indexed_results(engines_.size());
            std::vector<std::exception_ptr> failures(engines_.size());
            for_each_lobby([&](std::size_t lobby) {
                try {
                    std::optional<std::uint64_t> lobby_seed;
                    if (base_seed) lobby_seed = *base_seed + static_cast<std::uint64_t>(lobby);
                    indexed_results[lobby].emplace(
                        engines_[lobby]->reset(lobby_seed, capture_audit_snapshot));
                } catch (...) {
                    failures[lobby] = std::current_exception();
                }
            });
            rethrow_first_failure(failures);
            std::vector<tft::ResetResult> results;
            results.reserve(indexed_results.size());
            for (auto& result : indexed_results) {
                if (!result) throw std::runtime_error("Worker terminou sem publicar ResetResult.");
                results.push_back(std::move(*result));
            }
            auto batch = std::make_shared<NativeDecisionBatch>(std::move(results));
            has_reset_ = true;
            return batch;
        } catch (...) {
            has_reset_ = false;
            throw;
        }
    }

    std::shared_ptr<NativeDecisionBatch> step(const std::vector<std::vector<std::vector<std::int32_t>>>& batch_actions, bool capture_audit_snapshot = true) {
        ensure_open();
        if (!has_reset_) throw std::runtime_error("Execute reset() antes de step().");
        if (batch_actions.size() != engines_.size())
            throw py::value_error("actions deve conter exatamente uma entrada por lobby.");
        std::vector<std::array<tft::PlayerAction, tft::kPlayersPerLobby>> parsed_actions(engines_.size());
        try {
            for (std::size_t lobby = 0; lobby < engines_.size(); ++lobby) {
                const auto& raw = batch_actions[lobby];
                if (raw.size() != tft::kPlayersPerLobby)
                    throw py::value_error("Cada lobby deve conter exatamente 8 jogadores.");
                for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                    if (raw[player].size() != tft::kActionComponents)
                        throw py::value_error("Cada acao deve conter exatamente 6 componentes.");
                    for (std::size_t component = 0; component < tft::kActionComponents; ++component)
                        parsed_actions[lobby][player].values[component] = raw[player][component];
                }
            }
            auto results = execute_steps(parsed_actions, capture_audit_snapshot);
            return std::make_shared<NativeDecisionBatch>(std::move(results));
        } catch (...) {
            has_reset_ = false;
            throw;
        }
    }

    std::shared_ptr<NativeDecisionBatch> step_array(const py::array& batch_actions, bool capture_audit_snapshot = true) {
        ensure_open();
        if (!has_reset_) throw std::runtime_error("Execute reset() antes de step_array().");
        if (batch_actions.ndim() != 3
            || static_cast<std::size_t>(batch_actions.shape(0)) != engines_.size()
            || batch_actions.shape(1) != static_cast<py::ssize_t>(tft::kPlayersPerLobby)
            || batch_actions.shape(2) != static_cast<py::ssize_t>(tft::kActionComponents)) {
            throw py::value_error("actions deve ter shape [lobby, 8, 6].");
        }
        if (!(batch_actions.flags() & py::array::c_style))
            throw py::value_error("actions deve ser um array C-contiguous.");
        const bool is_int64 = batch_actions.dtype().is(py::dtype::of<std::int64_t>());
        const bool is_int32 = batch_actions.dtype().is(py::dtype::of<std::int32_t>());
        if (!is_int64 && !is_int32)
            throw py::type_error("actions deve usar dtype int64 ou int32 sem conversao implicita.");

        const auto buffer = batch_actions.request();
        const auto* values64 = is_int64
            ? static_cast<const std::int64_t*>(buffer.ptr) : nullptr;
        const auto* values32 = is_int32
            ? static_cast<const std::int32_t*>(buffer.ptr) : nullptr;
        const auto value_at = [&](std::size_t offset) -> std::int32_t {
            const std::int64_t value = is_int64
                ? values64[offset] : static_cast<std::int64_t>(values32[offset]);
            if (value < std::numeric_limits<std::int32_t>::min()
                || value > std::numeric_limits<std::int32_t>::max()) {
                throw py::value_error("action component excede o intervalo int32.");
            }
            return static_cast<std::int32_t>(value);
        };

        std::vector<std::array<tft::PlayerAction, tft::kPlayersPerLobby>> parsed_actions(engines_.size());
        try {
            for (std::size_t lobby = 0; lobby < engines_.size(); ++lobby) {
                for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                    const auto row = (lobby * tft::kPlayersPerLobby + player) * tft::kActionComponents;
                    for (std::size_t component = 0; component < tft::kActionComponents; ++component)
                        parsed_actions[lobby][player].values[component] = value_at(row + component);
                }
            }
            auto results = execute_steps(parsed_actions, capture_audit_snapshot);
            return std::make_shared<NativeDecisionBatch>(std::move(results));
        } catch (...) {
            has_reset_ = false;
            throw;
        }
    }

    std::shared_ptr<NativeAutoResetBatch> step_array_autoreset(const py::array& batch_actions, bool capture_audit_snapshot = true) {
        auto transition = step_array(batch_actions, capture_audit_snapshot);
        const auto done_array = py::cast<py::array_t<bool>>(transition->lobby_done());
        const auto* done_values = done_array.data();
        std::vector<std::uint8_t> terminal_rows(engines_.size(), 0);
        std::vector<std::optional<tft::ResetResult>> reset_results(engines_.size());
        try {
            std::vector<std::exception_ptr> failures(engines_.size());
            for (std::size_t lobby = 0; lobby < engines_.size(); ++lobby)
                terminal_rows[lobby] = done_values[lobby] ? 1 : 0;
            const bool has_terminal_lobbies = std::any_of(
                terminal_rows.begin(), terminal_rows.end(),
                [](std::uint8_t value) { return value != 0; });
            if (has_terminal_lobbies) {
                for_each_lobby([&](std::size_t lobby) {
                    if (!terminal_rows[lobby]) return;
                    try {
                        reset_results[lobby] = engines_[lobby]->reset(
                            std::nullopt, capture_audit_snapshot);
                    } catch (...) {
                        failures[lobby] = std::current_exception();
                    }
                });
                rethrow_first_failure(failures);
            }
            auto next_state = std::make_shared<NativeDecisionBatch>(
                *transition, std::move(reset_results), terminal_rows);
            return std::make_shared<NativeAutoResetBatch>(std::move(transition), std::move(next_state));
        } catch (...) {
            has_reset_ = false;
            throw;
        }
    }

    void set_anti_loop_metrics_enabled(bool enabled) {
        ensure_open();
        for (const auto& engine : engines_)
            engine->set_anti_loop_metrics_enabled(enabled);
    }

    py::dict anti_loop_metrics() const {
        ensure_open();
        std::array<tft::AntiLoopMetrics, tft::kPlayersPerLobby> aggregate{};
        for (const auto& engine : engines_) {
            const auto lobby_metrics = engine->get_anti_loop_metrics();
            for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player)
                accumulate_anti_loop_metrics(aggregate[player], lobby_metrics[player]);
        }
        return anti_loop_to_dict(aggregate);
    }

    void set_strategic_profile_metrics_enabled(bool enabled) {
        ensure_open();
        for (const auto& engine : engines_)
            engine->set_strategic_profile_metrics_enabled(enabled);
    }

    py::dict strategic_profile_capture_metrics() const {
        ensure_open();
        tft::StrategicProfileCaptureMetrics aggregate{};
        py::list per_lobby;
        for (std::size_t index = 0; index < engines_.size(); ++index) {
            const auto metrics = engines_[index]->get_strategic_profile_capture_metrics();
            aggregate.calls += metrics.calls;
            aggregate.total_nanoseconds += metrics.total_nanoseconds;
            aggregate.before_calls += metrics.before_calls;
            aggregate.before_nanoseconds += metrics.before_nanoseconds;
            aggregate.after_calls += metrics.after_calls;
            aggregate.after_nanoseconds += metrics.after_nanoseconds;
            aggregate.candidate_evaluations += metrics.candidate_evaluations;
            aggregate.trait_recalculations += metrics.trait_recalculations;

            py::dict lobby;
            lobby["lobby_index"] = index;
            lobby["calls"] = metrics.calls;
            lobby["total_nanoseconds"] = metrics.total_nanoseconds;
            lobby["before_calls"] = metrics.before_calls;
            lobby["before_nanoseconds"] = metrics.before_nanoseconds;
            lobby["after_calls"] = metrics.after_calls;
            lobby["after_nanoseconds"] = metrics.after_nanoseconds;
            lobby["candidate_evaluations"] = metrics.candidate_evaluations;
            lobby["trait_recalculations"] = metrics.trait_recalculations;
            per_lobby.append(std::move(lobby));
        }

        py::dict result;
        result["calls"] = aggregate.calls;
        result["total_nanoseconds"] = aggregate.total_nanoseconds;
        result["before_calls"] = aggregate.before_calls;
        result["before_nanoseconds"] = aggregate.before_nanoseconds;
        result["after_calls"] = aggregate.after_calls;
        result["after_nanoseconds"] = aggregate.after_nanoseconds;
        result["candidate_evaluations"] = aggregate.candidate_evaluations;
        result["trait_recalculations"] = aggregate.trait_recalculations;
        result["lobbies"] = std::move(per_lobby);
        return result;
    }

    void reset_strategic_profile_capture_metrics() {
        ensure_open();
        for (const auto& engine : engines_)
            engine->reset_strategic_profile_capture_metrics();
    }

    TFTEngine& engine(std::size_t index) {
        ensure_open();
        if (index >= engines_.size()) throw py::index_error("lobby index fora do intervalo.");
        return *engines_[index];
    }
    std::size_t lobby_count() const noexcept { return engines_.size(); }
    std::vector<std::string> engine_instance_ids() const {
        ensure_open();
        std::vector<std::string> ids;
        ids.reserve(engines_.size());
        for (const auto& engine : engines_) ids.push_back(engine->engine_instance_id());
        return ids;
    }
    std::size_t worker_count() const noexcept { return workers_.worker_count(); }
    void close() noexcept {
        if (closed_) return;
        workers_.shutdown();
        for (auto& engine : engines_) if (engine) {
            try { engine->close(); } catch (...) {}
        }
        closed_ = true;
        has_reset_ = false;
    }
private:
    template <typename Function>
    void for_each_lobby(Function&& function) {
        const bool sidecar_requires_serial = std::any_of(
            engines_.begin(), engines_.end(),
            [](const auto& engine) { return engine->has_strategic_audit_sidecar(); });
        if (sidecar_requires_serial) {
            for (std::size_t lobby = 0; lobby < engines_.size(); ++lobby) function(lobby);
        } else {
            workers_.parallel_for(engines_.size(), std::forward<Function>(function));
        }
    }

    static void rethrow_first_failure(const std::vector<std::exception_ptr>& failures) {
        for (const auto& failure : failures) {
            if (failure) std::rethrow_exception(failure);
        }
    }

    std::vector<tft::StepResult> execute_steps(
        const std::vector<std::array<tft::PlayerAction, tft::kPlayersPerLobby>>& actions,
        bool capture_audit_snapshot
    ) {
        std::vector<std::optional<tft::StepResult>> indexed_results(engines_.size());
        std::vector<std::exception_ptr> failures(engines_.size());
        for_each_lobby([&](std::size_t lobby) {
            try {
                indexed_results[lobby].emplace(
                    engines_[lobby]->step(actions[lobby], false, false, capture_audit_snapshot));
            } catch (...) {
                failures[lobby] = std::current_exception();
            }
        });
        rethrow_first_failure(failures);
        std::vector<tft::StepResult> results;
        results.reserve(indexed_results.size());
        for (auto& result : indexed_results) {
            if (!result) throw std::runtime_error("Worker terminou sem publicar StepResult.");
            results.push_back(std::move(*result));
        }
        return results;
    }

    void ensure_open() const {
        if (closed_) throw std::runtime_error("LobbyBatchManager ja foi encerrado.");
    }
    std::vector<std::unique_ptr<TFTEngine>> engines_;
    tft::NativeWorkerPool workers_;
    bool has_reset_{false};
    bool closed_{false};
};

}  // namespace

PYBIND11_MODULE(tft_engine, module) {

    // Export the canonical PPO-owned strategy catalog separately from the
    // EconomicController's shadow EconomicPosture enum.
    module.attr("PPO_STRATEGY_CONTRACT_ID") =
        tft::strategy::kPpoEconomicStrategyContractId;
    py::tuple ppo_strategy_choices(tft::strategy::kPpoEconomicStrategyNames.size());
    for (std::size_t index = 0;
         index < tft::strategy::kPpoEconomicStrategyNames.size(); ++index) {
        ppo_strategy_choices[static_cast<py::ssize_t>(index)] =
            py::str(tft::strategy::kPpoEconomicStrategyNames[index]);
    }
    module.attr("PPO_STRATEGY_CHOICES") = std::move(ppo_strategy_choices);

    py::class_<tft::SynergyEngine>(module, "SynergyManagerNative")
        .def(py::init<tft::TraitMilestones>(), py::arg("milestones") = tft::TraitMilestones{})
        .def("set_state", &tft::SynergyEngine::set_state,
             py::arg("active_traits"), py::arg("partial_traits") = tft::TraitCounts{})
        .def("calculate_multiplier", [](const tft::SynergyEngine& self, py::object active) {
            if (active.is_none()) return self.calculate_multiplier();
            const auto parsed = active.cast<tft::TraitCounts>();
            return self.calculate_multiplier(&parsed);
        }, py::arg("active_traits") = py::none())
        .def("get_all_multipliers", [](const tft::SynergyEngine& self, py::object active) {
            if (active.is_none()) return self.get_all_multipliers();
            const auto parsed = active.cast<tft::TraitCounts>();
            return self.get_all_multipliers(&parsed);
        }, py::arg("active_traits") = py::none())
        .def("get_trait_level", &tft::SynergyEngine::get_trait_level,
             py::arg("trait_name"), py::arg("count"))
        .def("get_unit_synergy_bonus", [](const tft::SynergyEngine& self,
                                          const std::vector<std::string>& traits,
                                          py::object focus) {
            if (focus.is_none()) return self.get_unit_synergy_bonus(traits);
            const auto parsed = focus.cast<tft::TraitFocus>();
            return self.get_unit_synergy_bonus(traits, &parsed);
        }, py::arg("unit_traits"), py::arg("comp_focus") = py::none());

    py::class_<tft::RewardManager>(module, "RewardManager")
        .def(py::init<>())
        .def_static("calculate_native_combat_reward",
            [](bool won, double damage_dealt, double damage_taken,
               std::int32_t enemy_alive, std::int32_t own_alive,
               bool evidence_available) {
                const auto result = tft::RewardManager::calculate_native_combat_reward(
                    won, damage_dealt, damage_taken, enemy_alive, own_alive,
                    evidence_available);
                py::dict value;
                value["contract_version"] = result.version;
                value["outcome"] = result.outcome;
                value["damage_dealt"] = result.damage_dealt;
                value["damage_taken"] = result.damage_taken;
                value["own_survivors"] = result.own_survivors;
                value["enemy_survivors"] = result.enemy_survivors;
                value["total"] = result.total;
                value["evidence_accepted"] = result.evidence_accepted;
                return value;
            },
            py::arg("won"), py::arg("damage_dealt"), py::arg("damage_taken"),
            py::arg("enemy_alive"), py::arg("own_alive"),
            py::arg("evidence_available"));

    module.doc() =
        "API Python do motor nativo de simulacao TFT.";

    // Contrato mínimo consumido pelo wrapper PPO:
    // reset -> step -> máscaras/diagnósticos de treino -> close.
    // Estado interno, hooks de fixture e consultas de implementação não
    // atravessam a fronteira Python/C++.
    py::class_<NativeAuditSnapshotHandle>(module, "NativeAuditSnapshotHandle")
        .def("to_dict", &NativeAuditSnapshotHandle::to_dict)
        .def("to_envelope_dict", &NativeAuditSnapshotHandle::to_envelope_dict)
        .def("player", &NativeAuditSnapshotHandle::player, py::arg("index"))
        .def("player_count", &NativeAuditSnapshotHandle::player_count)
        .def("keys", &NativeAuditSnapshotHandle::keys)
        .def("get", &NativeAuditSnapshotHandle::get,
             py::arg("field"), py::arg("default_value") = py::none())
        .def("__getitem__", &NativeAuditSnapshotHandle::item)
        .def("combat_events", &NativeAuditSnapshotHandle::combat_events, py::arg("field"));
    // Internal owner used only by NativeDecisionBatch; PPO accesses the
    // carrier through the native batch projection, never through Python fields.
    py::class_<NativeSemanticProjectionCarrierHandle>(
        module, "_NativeSemanticProjectionCarrierHandle");

    py::class_<TFTEngine>(module, "TFTLobby")
        .def(
            py::init<std::uint64_t, std::string, std::string>(),
            py::arg("seed") = 0,
            py::arg("catalog_path") = "",
            py::arg("item_catalog_path") = ""
        )
        .def(
            "reset",
            [](TFTEngine& self, py::object seed) {
                std::optional<std::uint64_t> parsed_seed;
                if (!seed.is_none()) {
                    if (!py::isinstance<py::int_>(seed) || PyBool_Check(seed.ptr())) {
                        throw py::type_error(
                            "seed deve ser um inteiro nao negativo ou None."
                        );
                    }
                    try {
                        parsed_seed = seed.cast<std::uint64_t>();
                    } catch (const py::cast_error&) {
                        throw py::value_error(
                            "seed deve estar entre 0 e 18446744073709551615."
                        );
                    }
                }
                return reset_to_dict(self.reset(parsed_seed));
            },
            py::arg("seed") = py::none()
        )
        .def(
            "step",
            [](TFTEngine& self,
               const std::vector<std::vector<std::int32_t>>& raw_actions,
               bool timer_enabled,
               bool timer_expired) {
                if (raw_actions.size() != tft::kPlayersPerLobby) {
                    throw py::value_error("actions deve conter 8 jogadores.");
                }

                std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions{};
                for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                    if (raw_actions[player].size() != tft::kActionComponents) {
                        throw py::value_error(
                            "Cada acao deve conter 6 componentes."
                        );
                    }
                    for (std::size_t component = 0;
                         component < tft::kActionComponents;
                         ++component) {
                        actions[player].values[component] =
                            raw_actions[player][component];
                    }
                }
                return step_to_dict(self.step(actions, timer_enabled, timer_expired));
            },
            py::arg("actions"),
            py::arg("timer_enabled") = false,
            py::arg("timer_expired") = false
        )
        .def(
            "validate_actions",
            [](TFTEngine& self, const std::vector<std::vector<std::int32_t>>& raw_actions) {
                if (raw_actions.size() != tft::kPlayersPerLobby)
                    throw py::value_error("actions deve conter 8 jogadores.");
                std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions{};
                for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
                    if (raw_actions[player].size() != tft::kActionComponents)
                        throw py::value_error("Cada acao deve conter 6 componentes.");
                    for (std::size_t component = 0; component < tft::kActionComponents; ++component)
                        actions[player].values[component] = raw_actions[player][component];
                }
                const auto events = self.validate_actions(actions);
                py::list result;
                for (const auto& event : events) {
                    py::dict item;
                    item["contract_id"] = event.contract_id;
                    item["contract_version"] = event.contract_version;
                    item["event_id"] = event.event_id;
                    item["engine_instance_id"] = event.engine_instance_id;
                    item["episode_id"] = event.episode_id;
                    item["player_id"] = event.player_id;
                    item["source_player_decision_sequence"] = event.source_player_decision_sequence;
                    item["outcome_player_decision_sequence"] = event.outcome_player_decision_sequence;
                    item["event_sequence"] = event.event_sequence;
                    item["action_type"] = event.action_type;
                    item["action_family"] = event.action_family;
                    item["requested_action"] = event.requested_action;
                    item["normalized_action"] = event.normalized_action;
                    item["effective_action"] = event.effective_action;
                    item["mask_permitted"] = event.mask_permitted;
        item["preflight_accepted"] = event.preflight_accepted;
                    item["handler_applied"] = event.handler_applied;
                    item["decision_advanced"] = event.decision_advanced;
        item["execution_status"] = event.execution_status;
                    item["status_reason"] = event.status_reason;
                    item["status_detail"] = event.status_detail;
                    item["action_efficiency_contract_id"] = event.action_efficiency_contract_id;
                    item["action_efficiency_contract_version"] = event.action_efficiency_contract_version;
                    item["action_efficiency_evidence_available"] = event.action_efficiency_evidence_available;
                    item["action_efficiency_prior_repeats"] = event.action_efficiency_prior_repeats;
                    item["action_efficiency_reward"] = event.action_efficiency_reward;
                    result.append(std::move(item));
                }
                return result;
            },
            py::arg("actions")
        )
        .def_property_readonly(
            "engine_instance_id",
            &TFTEngine::engine_instance_id
        )
        .def(
            "adapt_opgg_compositions_json",
            &TFTEngine::adapt_opgg_compositions_json,
            py::arg("catalog_json")
        )
        .def(
            "get_champion_id_map",
            [](const TFTEngine& self) {
                py::dict result;
                for (const auto& [internal_id, api_name] : self.get_champion_api_name_map()) {
                    result[py::str(api_name)] = internal_id;
                }
                return result;
            }
        )
        .def("get_composition_diagnostics_jsonl", &TFTEngine::get_composition_diagnostics_jsonl)
        .def("clear_composition_diagnostics", &TFTEngine::clear_composition_diagnostics)
        .def("get_strategic_direction_pivot_audit_records", &TFTEngine::get_strategic_direction_pivot_audit_records)
        .def("clear_strategic_direction_pivot_audit_records", &TFTEngine::clear_strategic_direction_pivot_audit_records)
        .def("drain_strategic_direction_pivot_audit_records", &TFTEngine::drain_strategic_direction_pivot_audit_records)
        .def("set_strategic_direction_pivot_audit_path",
             &TFTEngine::set_strategic_direction_pivot_audit_path, py::arg("path"))
        .def("get_audit_snapshot", [](const TFTEngine& self) {
            return audit_snapshot_to_dict(self.get_audit_snapshot());
        })
        .def(
            "get_action_masks",
            [](const TFTEngine& self) {
                return masks_to_list(self.get_action_masks());
            }
        )
        .def("set_anti_loop_metrics_enabled", &TFTEngine::set_anti_loop_metrics_enabled, py::arg("enabled"))
        .def(
            "get_anti_loop_metrics",
            [](const TFTEngine& self) {
                return anti_loop_to_dict(self.get_anti_loop_metrics());
            }
        )
        .def("get_strategic_profile_capture_metrics", [](const TFTEngine& self) {
            const auto metrics = self.get_strategic_profile_capture_metrics();
            py::dict result;
            result["calls"] = metrics.calls;
            result["total_nanoseconds"] = metrics.total_nanoseconds;
            result["before_calls"] = metrics.before_calls;
            result["before_nanoseconds"] = metrics.before_nanoseconds;
            result["after_calls"] = metrics.after_calls;
            result["after_nanoseconds"] = metrics.after_nanoseconds;
            result["candidate_evaluations"] = metrics.candidate_evaluations;
            result["trait_recalculations"] = metrics.trait_recalculations;
            return result;
        })
        .def("reset_strategic_profile_capture_metrics", &TFTEngine::reset_strategic_profile_capture_metrics)
        .def("set_strategic_profile_metrics_enabled", &TFTEngine::set_strategic_profile_metrics_enabled, py::arg("enabled"))
        // Contrato público de diagnóstico e fixtures de paridade.
        // Não faz parte do caminho de execução normal do Trainer.
        .def(
            "get_public_state",
            [](const TFTEngine& self) {
                return public_state_to_dict(self.get_public_state());
            }
        )
        .def("get_unit_comp_score", &TFTEngine::get_unit_comp_score,
             py::arg("player_id"), py::arg("champion_api_name"),
             py::arg("star") = 1)
        .def("is_core_unit", &TFTEngine::is_core_unit,
             py::arg("player_id"), py::arg("champion_api_name"))
        .def("is_core_trait", &TFTEngine::is_core_trait,
             py::arg("player_id"), py::arg("trait"))
        .def("set_unit_for_testing", &TFTEngine::set_unit_for_testing,
             py::arg("player_id"), py::arg("on_board"), py::arg("slot"),
             py::arg("champion_api_name"), py::arg("star") = 1)
        .def("grant_item_component", &TFTEngine::grant_item_component,
             py::arg("player_id"), py::arg("component_id"))
        .def("grant_completed_item", &TFTEngine::grant_completed_item,
             py::arg("player_id"), py::arg("item_id"))
        .def("grant_component_anvil_for_testing", &TFTEngine::grant_component_anvil_for_testing,
             py::arg("player_id"), py::arg("options"))
        .def("add_item_component_for_testing", &TFTEngine::add_item_component_for_testing,
             py::arg("player_id"), py::arg("component_id"))
        .def("add_completed_item_for_testing", &TFTEngine::add_completed_item_for_testing,
             py::arg("player_id"), py::arg("item_id"))
        .def("set_player_alive_for_testing", &TFTEngine::set_player_alive_for_testing,
             py::arg("player_id"), py::arg("alive"))
        .def("set_player_hp_for_testing", &TFTEngine::set_player_hp_for_testing,
             py::arg("player_id"), py::arg("hp"))
        .def("set_player_economy_for_testing", &TFTEngine::set_player_economy_for_testing,
             py::arg("player_id"), py::arg("gold"), py::arg("level"), py::arg("xp"))
        .def("set_shop_offer_for_testing", &TFTEngine::set_shop_offer_for_testing,
             py::arg("player_id"), py::arg("slot"), py::arg("champion_api_name"))
        .def("set_next_shop_roll_for_testing", &TFTEngine::set_next_shop_roll_for_testing,
             py::arg("player_id"), py::arg("champion_api_names"))
        .def("pool_available", &TFTEngine::pool_available, py::arg("champion_internal_id"))
        .def("pool_initial_count", &TFTEngine::pool_initial_count, py::arg("champion_internal_id"))
        .def("pool_total_available", &TFTEngine::pool_total_available)
        .def_property_readonly("observation_dim", &TFTEngine::observation_dim)
        .def_property_readonly("episode_id", &TFTEngine::episode_id)
        .def_property_readonly("round", &TFTEngine::round)
        .def_property_readonly("stage", &TFTEngine::stage)
        .def_property_readonly("alive_players", &TFTEngine::alive_players)
        .def_property_readonly("is_done", &TFTEngine::is_done)
        .def("close", &TFTEngine::close);



    py::enum_<tft::ContextAvailability>(module, "ContextAvailability")
        .value("COMPLETE", tft::ContextAvailability::Complete)
        .value("PARTIAL", tft::ContextAvailability::Partial)
        .value("EMPTY", tft::ContextAvailability::Empty)
        .value("UNKNOWN", tft::ContextAvailability::Unknown)
        .value("MISSING", tft::ContextAvailability::Missing)
        .value("STALE", tft::ContextAvailability::Stale)
        .value("INCOMPATIBLE", tft::ContextAvailability::Incompatible)
        .value("NOT_APPLICABLE", tft::ContextAvailability::NotApplicable);

    py::class_<tft::NativeSpatialContext, std::shared_ptr<tft::NativeSpatialContext>>(
        module, "NativeSpatialContext")
        .def_property_readonly("contract_id", [](const tft::NativeSpatialContext&) {
            return tft::NativeSpatialContext::kContractId;
        })
        .def_property_readonly("contract_version", [](const tft::NativeSpatialContext&) {
            return tft::NativeSpatialContext::kContractVersion;
        })
        .def_property_readonly("geometry_id", &tft::NativeSpatialContext::geometry_id)
        .def_property_readonly("geometry_version", &tft::NativeSpatialContext::geometry_version)
        .def_property_readonly("rows", &tft::NativeSpatialContext::rows)
        .def_property_readonly("columns", &tft::NativeSpatialContext::columns)
        .def_property_readonly("availability", &tft::NativeSpatialContext::availability)
        .def_property_readonly("player_index", &tft::NativeSpatialContext::player_index)
        .def_property_readonly("engine_instance_id", &tft::NativeSpatialContext::engine_instance_id)
        .def_property_readonly("episode_id", &tft::NativeSpatialContext::episode_id)
        .def_property_readonly("snapshot_sequence", &tft::NativeSpatialContext::snapshot_sequence)
        .def_property_readonly("player_decision_sequence", &tft::NativeSpatialContext::player_decision_sequence)
        .def("row_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->row_buffer();
            py::array_t<std::int32_t> result({28}, {static_cast<py::ssize_t>(sizeof(std::int32_t))},
                values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("column_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->column_buffer();
            py::array_t<std::int32_t> result({28}, {static_cast<py::ssize_t>(sizeof(std::int32_t))},
                values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("occupancy_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->occupancy_buffer();
            py::array_t<std::uint8_t> result({28}, {static_cast<py::ssize_t>(sizeof(std::uint8_t))},
                values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("catalog_id_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->catalog_id_buffer();
            py::array_t<std::int32_t> result({28}, {static_cast<py::ssize_t>(sizeof(std::int32_t))},
                values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("role_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->role_buffer();
            py::array_t<std::int32_t> result({28}, {static_cast<py::ssize_t>(sizeof(std::int32_t))},
                values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("stats_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->stats_buffer();
            py::array_t<float> result({28, 5},
                {static_cast<py::ssize_t>(5 * sizeof(float)), static_cast<py::ssize_t>(sizeof(float))},
                values.front().data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def("attack_range_buffer", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            const auto& values = context->attack_range_buffer();
            py::array_t<double> result({28},
                {static_cast<py::ssize_t>(sizeof(double))}, values.data(), py::cast(context));
            result.attr("setflags")(false); return result;
        })
        .def_property_readonly("unit_uuids", [](const tft::NativeSpatialContext& context) {
            py::list result; for (const auto& unit : context.metrics().board) result.append(unit.uuid);
            return result;
        })
        .def_property_readonly("champion_ids", [](const tft::NativeSpatialContext& context) {
            py::list result; for (const auto& unit : context.metrics().board) result.append(unit.champion_id);
            return result;
        })
        .def_property_readonly("unit_traits", [](const tft::NativeSpatialContext& context) {
            py::list result;
            for (const auto& unit : context.metrics().board) result.append(py::cast(unit.trait_names));
            return result;
        })
        .def_property_readonly("relations", [](std::shared_ptr<tft::NativeSpatialContext> context) {
            // NativeSpatialRelation is exactly three contiguous int32 fields.
            // Expose the existing immutable vector directly; the Python array
            // retains the context as its owner and therefore cannot outlive it.
            static_assert(sizeof(tft::NativeSpatialRelation) == 3 * sizeof(std::int32_t));
            static_assert(offsetof(tft::NativeSpatialRelation, source_slot) == 0);
            static_assert(offsetof(tft::NativeSpatialRelation, target_slot) == sizeof(std::int32_t));
            static_assert(offsetof(tft::NativeSpatialRelation, kind) == 2 * sizeof(std::int32_t));
            const auto& values = context->relations();
            const auto* data = values.empty()
                ? context->empty_relations_data()
                : reinterpret_cast<const std::int32_t*>(values.data());
            py::array_t<std::int32_t> result(
                {static_cast<py::ssize_t>(values.size()), static_cast<py::ssize_t>(3)},
                {static_cast<py::ssize_t>(3 * sizeof(std::int32_t)),
                 static_cast<py::ssize_t>(sizeof(std::int32_t))},
                data,
                py::cast(context)
            );
            result.attr("setflags")(false);
            return result;
        })
        .def_property_readonly("board_metrics", [](const tft::NativeSpatialContext& context) {
            const auto& p = context.metrics(); py::dict result;
            result["quality"] = p.board_quality_score;
            result["positional"] = p.board_positional_score;
            result["structural"] = p.board_structural_score;
            result["quality_delta"] = p.board_quality_delta;
            result["exposed_carries"] = p.board_exposed_carries;
            result["frontline_count"] = p.board_frontline_count;
            result["isolated_frontline_count"] = p.board_isolated_frontline_count;
            result["frontline_lane_count"] = p.board_frontline_lane_count;
            result["exposed_main_carries"] = p.board_exposed_main_carries;
            result["fragile_frontline_count"] = p.board_fragile_frontline_count;
            result["missing_frontline_count"] = p.board_missing_frontline_count;
            result["missing_backline_count"] = p.board_missing_backline_count;
            return result;
        });

    py::class_<tft::NativeDecisionContext, std::shared_ptr<tft::NativeDecisionContext>>(
        module, "NativeDecisionContext")
        .def_property_readonly("availability", [](const tft::NativeDecisionContext& context) {
            return context.availability();
        })
        .def_property_readonly("engine_instance_id", [](const tft::NativeDecisionContext& context) {
            return context.snapshot().engine_instance_id;
        })
        .def_property_readonly("episode_id", [](const tft::NativeDecisionContext& context) {
            return context.snapshot().episode_id;
        })
        .def_property_readonly("snapshot_sequence", [](const tft::NativeDecisionContext& context) {
            return context.snapshot().snapshot_sequence;
        })
        .def_property_readonly("round", [](const tft::NativeDecisionContext& context) {
            return context.snapshot().round;
        })
        .def_property_readonly("shared_pool", [](const tft::NativeDecisionContext& context) {
            const auto& pool = context.shared_pool();
            py::dict result;
            result["contract_id"] = pool.contract_id;
            result["contract_version"] = pool.contract_version;
            result["producer"] = pool.producer;
            result["catalog_fingerprint"] = pool.catalog_fingerprint;
            result["total_available"] = pool.total_available;
            py::list champions;
            for (const auto& champion : pool.champions) {
                py::dict row;
                row["champion_internal_id"] = champion.champion_internal_id;
                row["champion_id"] = champion.champion_id;
                row["cost"] = champion.cost;
                row["initial_count"] = champion.initial_count;
                row["available_count"] = champion.available_count;
                champions.append(std::move(row));
            }
            result["champions"] = std::move(champions);
            return result;
        })
        .def("player", [](std::shared_ptr<tft::NativeDecisionContext> context, std::size_t index) {
            const auto owner = py::cast(context);
            return audit_player_snapshot_to_dict(context->player(index), false, owner);
        }, py::arg("index"))
        .def("provenance", [](const tft::NativeDecisionContext& context, std::size_t index) {
            const auto source = context.provenance(index);
            py::dict result;
            result["producer"] = source.producer;
            result["source_namespace"] = source.source_namespace;
            result["contract_version"] = source.contract_version;
            result["episode_id"] = source.episode_id;
            result["snapshot_sequence"] = source.snapshot_sequence;
            result["player_decision_sequence"] = source.player_decision_sequence;
            return result;
        }, py::arg("player_index"))
        .def_property_readonly("player_count", &tft::NativeDecisionContext::player_count)
        .def("spatial_context", [](std::shared_ptr<tft::NativeDecisionContext> context, std::size_t player_index) {
            return std::make_shared<tft::NativeSpatialContext>(context->snapshot_owner(), player_index);
        }, py::arg("player_index"))
        .def_property_readonly("temporal_history_availability", &tft::NativeDecisionContext::temporal_history_availability)
        .def_property_readonly("temporal_events", [](const tft::NativeDecisionContext& context) {
            py::list result;
            for (const auto& event : context.temporal_events()) {
                py::dict row;
                row["contract_id"] = event.contract_id;
                row["contract_version"] = event.contract_version;
                row["event_id"] = event.event_id;
                row["event_type"] = event.event_type;
                row["scope"] = event.scope;
                row["engine_instance_id"] = event.engine_instance_id;
                row["episode_id"] = event.episode_id;
                row["global_sequence"] = event.global_sequence;
                row["player_sequence"] = event.player_sequence;
                row["player_id"] = event.player_id;
                row["round"] = event.round;
                row["stage"] = event.stage;
                row["causal_event_id"] = event.causal_event_id;
                row["source_player_decision_sequence"] = event.source_player_decision_sequence;
                row["observed_player_decision_sequence"] = event.observed_player_decision_sequence;
                row["fact_source"] = event.fact_source;
                row["transition_kind"] = event.transition_kind;
                row["identity_before"] = event.identity_before;
                row["identity_after"] = event.identity_after;
                row["unit_uuid"] = event.unit_uuid;
                row["related_unit_uuid"] = event.related_unit_uuid;
                row["resource"] = event.resource;
                row["delta"] = event.delta;
                row["value_before"] = event.value_before;
                row["value_after"] = event.value_after;
                row["delayed"] = event.delayed;
                result.append(std::move(row));
            }
            return result;
        })
        .def("temporal_causal_anchor_ids", [](const tft::NativeDecisionContext& context, std::size_t player_index) {
            return context.temporal_causal_anchor_ids(player_index);
        }, py::arg("player_index"))
        .def("anti_loop_history_availability", &tft::NativeDecisionContext::anti_loop_history_availability)
        .def("anti_loop_history", [](const tft::NativeDecisionContext& context, std::size_t player_index) {
            const auto& history = context.anti_loop_history(player_index);
            py::dict result;
            result["contract_id"] = history.contract_id;
            result["contract_version"] = history.contract_version;
            result["current_round"] = history.current_round;
            result["state_window_rounds"] = history.state_window_rounds;
            result["position_history_hashes"] = history.position_history_hashes;
            py::list positions;
            for (const auto& position : history.position_history) {
                py::dict row;
                row["board_unit_identities"] = position.board_unit_identities;
                row["bench_unit_identities"] = position.bench_unit_identities;
                row["fingerprint"] = position.fingerprint;
                positions.append(std::move(row));
            }
            result["position_history"] = std::move(positions);
            result["state_visit_hashes"] = history.state_visit_hashes;
            result["state_visit_counts"] = history.state_visit_counts;
            result["state_visit_rounds"] = history.state_visit_rounds;
            result["state_visit_repeated"] = history.state_visit_repeated;
            py::list moves;
            for (const auto& move : history.move_history) {
                py::dict row;
                row["move_type"] = move.move_type;
                row["source"] = move.source;
                row["target"] = move.target;
                row["unit_uuid"] = move.unit_uuid;
                row["displaced_unit_uuid"] = move.displaced_unit_uuid;
                moves.append(std::move(row));
            }
            result["move_history"] = std::move(moves);
            py::list blocked;
            for (const auto& move : history.blocked_moves) {
                py::dict row;
                row["move_type"] = move.move_type;
                row["source"] = move.source;
                row["target"] = move.target;
                row["unit_uuid"] = move.unit_uuid;
                row["displaced_unit_uuid"] = move.displaced_unit_uuid;
                blocked.append(std::move(row));
            }
            result["blocked_moves"] = std::move(blocked);
            return result;
        }, py::arg("player_index"))
        .def("player_sequence_availability", &tft::NativeDecisionContext::player_sequence_availability)
        .def("strategic_availability", &tft::NativeDecisionContext::strategic_availability)
        .def("item_inventory_availability", &tft::NativeDecisionContext::item_inventory_availability)
        .def("pending_anvil_availability", &tft::NativeDecisionContext::pending_anvil_availability);

    py::class_<NativeDecisionIdentity>(module, "NativeDecisionIdentity")
        .def_readonly("engine_instance_id", &NativeDecisionIdentity::engine_instance_id)
        .def_readonly("episode_id", &NativeDecisionIdentity::episode_id)
        .def_readonly("snapshot_sequence", &NativeDecisionIdentity::snapshot_sequence)
        .def_readonly("player_count", &NativeDecisionIdentity::player_count);
    py::class_<NativeDecisionIdentityBatch, std::shared_ptr<NativeDecisionIdentityBatch>>(
        module, "NativeDecisionIdentityBatch")
        .def("__len__", &NativeDecisionIdentityBatch::size)
        .def("__getitem__", &NativeDecisionIdentityBatch::at,
            py::arg("lobby_index"), py::return_value_policy::reference_internal);

    py::class_<NativeRolloutActionContextBatch, std::shared_ptr<NativeRolloutActionContextBatch>>(
        module, "NativeRolloutActionContextBatch")
        .def("__len__", &NativeRolloutActionContextBatch::size)
        .def("validate_for_rollout", &NativeRolloutActionContextBatch::validate_for_rollout)
        .def("action_efficiency_rows", &NativeRolloutActionContextBatch::action_efficiency_rows)
        .def("trace_count", &NativeRolloutActionContextBatch::trace_count, py::arg("lobby_index"))
        .def("outcome_count", &NativeRolloutActionContextBatch::outcome_count, py::arg("lobby_index"))
        .def("temporal_count", &NativeRolloutActionContextBatch::temporal_count, py::arg("lobby_index"))
        .def("engine_instance_id", &NativeRolloutActionContextBatch::engine_instance_id, py::arg("lobby_index"))
        .def("episode_id", &NativeRolloutActionContextBatch::episode_id, py::arg("lobby_index"))
        .def("round", &NativeRolloutActionContextBatch::round, py::arg("lobby_index"))
        .def("combat_reward_round", &NativeRolloutActionContextBatch::combat_reward_round, py::arg("lobby_index"))
        .def("temporal_history_complete", &NativeRolloutActionContextBatch::temporal_history_complete, py::arg("lobby_index"))
        .def("__getitem__", &NativeRolloutActionContextBatch::to_dict, py::arg("lobby_index"));

    py::class_<NativeSemanticIdentityRows, std::shared_ptr<NativeSemanticIdentityRows>>(module, "NativeSemanticIdentityRows")
        .def("__len__", &NativeSemanticIdentityRows::size)
        .def("__getitem__", &NativeSemanticIdentityRows::at);
    py::class_<NativeSemanticEntityIdentityRows, std::shared_ptr<NativeSemanticEntityIdentityRows>>(module, "NativeSemanticEntityIdentityRows")
        .def("__len__", &NativeSemanticEntityIdentityRows::size)
        .def("__getitem__", &NativeSemanticEntityIdentityRows::at);
    py::class_<NativeSemanticCatalog, std::shared_ptr<NativeSemanticCatalog>>(module, "NativeSemanticCatalog")
        .def(py::init<const py::dict&, const std::string&, const std::string&>(),
            py::arg("catalog_map"), py::arg("catalog_fingerprint"), py::arg("semantic_contract_hash"))
        .def_property_readonly("catalog_fingerprint", &NativeSemanticCatalog::catalog_fingerprint)
        .def_property_readonly("semantic_contract_hash", &NativeSemanticCatalog::semantic_contract_hash);

    py::class_<NativeDecisionBatch, std::shared_ptr<NativeDecisionBatch>>(module, "NativeDecisionBatch")
        .def_property_readonly("contract_id", [](const NativeDecisionBatch&) { return "tft.native-decision-batch"; })
        .def_property_readonly("contract_version", [](const NativeDecisionBatch&) { return NativeDecisionBatch::kContractVersion; })
        .def_property_readonly("kind", &NativeDecisionBatch::kind)
        .def_property_readonly("lobby_count", &NativeDecisionBatch::size)
        .def_property_readonly("players_per_lobby", [](const NativeDecisionBatch&) { return NativeDecisionBatch::kPlayers; })
        .def_property_readonly("observation_dim", &NativeDecisionBatch::observation_dim)
        .def_property_readonly("action_mask_width", &NativeDecisionBatch::mask_width)
        .def_property_readonly("action_context_contract_id", [](const NativeDecisionBatch&) { return "tft.engine.action-context"; })
        .def_property_readonly("action_context_contract_version", [](const NativeDecisionBatch&) { return 1; })
        .def_property_readonly("action_mask_contract_id", [](const NativeDecisionBatch&) { return "tft.action-masks.packed"; })
        .def_property_readonly("action_mask_contract_version", [](const NativeDecisionBatch&) { return 1; })
        .def_property_readonly("action_mask_layout", [](const NativeDecisionBatch&) { return "type,shop,bench_source,board_target,board_source,board_move_target,bench_move_source,bench_to_board_target,item_inventory,item_component_first,item_component_pair,item_target"; })
        .def_property_readonly("observations", &NativeDecisionBatch::observations)
        .def_property_readonly("action_masks", &NativeDecisionBatch::action_masks)
        .def_property_readonly("rewards", &NativeDecisionBatch::rewards)
        .def_property_readonly("action_rewards", &NativeDecisionBatch::action_rewards)
        .def_property_readonly("combat_rewards", &NativeDecisionBatch::combat_rewards)
        .def_property_readonly("placement_rewards", &NativeDecisionBatch::placement_rewards)
        .def_property_readonly("dones", &NativeDecisionBatch::dones)
        .def_property_readonly("lobby_done", &NativeDecisionBatch::lobby_done)
        .def_property_readonly("terminal_placements", &NativeDecisionBatch::terminal_placements)
        .def_property_readonly("terminal_ranking", &NativeDecisionBatch::terminal_ranking)
        .def_property_readonly("terminal_rounds", &NativeDecisionBatch::terminal_rounds)
        .def("lobby_result", &NativeDecisionBatch::lobby_result, py::arg("index"))
        .def_property_readonly("lobby_results", &NativeDecisionBatch::lobby_results)
        .def("action_context", &NativeDecisionBatch::action_context, py::arg("lobby_index"))
        .def("semantic_projection", &NativeDecisionBatch::semantic_projection, py::arg("catalog"))
        .def("ppo_input", &NativeDecisionBatch::ppo_input, py::arg("catalog"))
        .def("native_context", &NativeDecisionBatch::native_context, py::arg("lobby_index"))
        .def("__len__", &NativeDecisionBatch::size)
        .def("__getitem__", &NativeDecisionBatch::lobby_result);

    py::class_<NativeAutoResetBatch, std::shared_ptr<NativeAutoResetBatch>>(module, "NativeAutoResetBatch")
        .def_property_readonly("contract_id", [](const NativeAutoResetBatch&) { return "tft.native-auto-reset-batch"; })
        .def_property_readonly("contract_version", [](const NativeAutoResetBatch&) { return 1; })
        .def_property_readonly("kind", &NativeAutoResetBatch::kind)
        .def_property_readonly("lobby_count", &NativeAutoResetBatch::size)
        .def_property_readonly("players_per_lobby", [](const NativeAutoResetBatch&) { return NativeDecisionBatch::kPlayers; })
        .def_property_readonly("observation_dim", &NativeAutoResetBatch::observation_dim)
        .def_property_readonly("action_mask_width", &NativeAutoResetBatch::mask_width)
        .def_property_readonly("action_context_contract_id", [](const NativeAutoResetBatch&) { return "tft.engine.action-context"; })
        .def_property_readonly("action_context_contract_version", [](const NativeAutoResetBatch&) { return 1; })
        .def_property_readonly("action_mask_contract_id", [](const NativeAutoResetBatch&) { return "tft.action-masks.packed"; })
        .def_property_readonly("action_mask_contract_version", [](const NativeAutoResetBatch&) { return 1; })
        .def_property_readonly("observations", &NativeAutoResetBatch::observations)
        .def_property_readonly("action_masks", &NativeAutoResetBatch::action_masks)
        .def_property_readonly("rewards", &NativeAutoResetBatch::rewards)
        .def_property_readonly("action_rewards", &NativeAutoResetBatch::action_rewards)
        .def_property_readonly("combat_rewards", &NativeAutoResetBatch::combat_rewards)
        .def_property_readonly("placement_rewards", &NativeAutoResetBatch::placement_rewards)
        .def_property_readonly("dones", &NativeAutoResetBatch::dones)
        .def_property_readonly("lobby_done", &NativeAutoResetBatch::lobby_done)
        .def_property_readonly("terminal_placements", &NativeAutoResetBatch::terminal_placements)
        .def_property_readonly("terminal_ranking", &NativeAutoResetBatch::terminal_ranking)
        .def_property_readonly("terminal_rounds", &NativeAutoResetBatch::terminal_rounds)
        .def_property_readonly("transition", &NativeAutoResetBatch::transition)
        .def_property_readonly("next_state", &NativeAutoResetBatch::next_state)
        .def("lobby_result", &NativeAutoResetBatch::lobby_result, py::arg("index"))
        .def("terminal_snapshot", &NativeAutoResetBatch::terminal_snapshot, py::arg("index"))
        .def_property_readonly("lobby_results", &NativeAutoResetBatch::lobby_results)
        .def("action_context", &NativeAutoResetBatch::action_context, py::arg("lobby_index"))
        .def("rollout_action_context", &NativeAutoResetBatch::rollout_action_context, py::arg("lobby_index"))
        .def("semantic_projection", &NativeAutoResetBatch::semantic_projection, py::arg("catalog"))
        .def("ppo_input", &NativeAutoResetBatch::ppo_input, py::arg("catalog"))
        .def("native_context", &NativeAutoResetBatch::native_context, py::arg("lobby_index"))
        .def("__len__", &NativeAutoResetBatch::size)
        .def("__getitem__", &NativeAutoResetBatch::lobby_result);

    py::class_<NativeLobbyBatchManager>(module, "LobbyBatchManager")
        .def(py::init<std::size_t, std::uint64_t, const std::string&, const std::string&, std::size_t>(),
            py::arg("lobby_count"), py::arg("base_seed") = 0,
            py::arg("catalog_path") = "", py::arg("item_catalog_path") = "",
            py::arg("worker_count") = 0)
        .def("reset", &NativeLobbyBatchManager::reset, py::arg("seed") = py::none(),
             py::arg("capture_audit_snapshot") = true)
        .def("engine", &NativeLobbyBatchManager::engine, py::arg("index"), py::return_value_policy::reference_internal)
        .def("step", &NativeLobbyBatchManager::step, py::arg("actions"),
             py::arg("capture_audit_snapshot") = true)
        .def("step_array", &NativeLobbyBatchManager::step_array, py::arg("actions"),
             py::arg("capture_audit_snapshot") = true)
        .def("step_array_autoreset", &NativeLobbyBatchManager::step_array_autoreset, py::arg("actions"),
             py::arg("capture_audit_snapshot") = true)
        .def("anti_loop_metrics", &NativeLobbyBatchManager::anti_loop_metrics)
        .def("set_anti_loop_metrics_enabled", &NativeLobbyBatchManager::set_anti_loop_metrics_enabled, py::arg("enabled"))
        .def("get_strategic_profile_capture_metrics",
             &NativeLobbyBatchManager::strategic_profile_capture_metrics)
        .def("reset_strategic_profile_capture_metrics",
             &NativeLobbyBatchManager::reset_strategic_profile_capture_metrics)
        .def("set_strategic_profile_metrics_enabled",
             &NativeLobbyBatchManager::set_strategic_profile_metrics_enabled,
             py::arg("enabled"))
        .def_property_readonly("lobby_count", &NativeLobbyBatchManager::lobby_count)
        .def_property_readonly("worker_count", &NativeLobbyBatchManager::worker_count)
        .def_property_readonly("engine_instance_ids", &NativeLobbyBatchManager::engine_instance_ids)
        .def("close", &NativeLobbyBatchManager::close);


    // CombatProfileManager.py parity API. This is deliberately stateless:
    // Python's mutable profile cache remains a Python lifecycle detail.
    module.def("combat_profile_get_profile", [](py::dict unit) {
        auto numeric = [&unit](const char* key, double fallback = 0.0) {
            if (!unit.contains(key) || unit[key].is_none()) return fallback;
            try { return py::cast<double>(unit[key]); } catch (...) { return fallback; }
        };
        auto text_value = [](py::handle value) -> std::string {
            if (py::isinstance<py::str>(value)) return py::cast<std::string>(value);
            return {};
        };
        std::string ability_text;
        if (unit.contains("ability")) {
            py::handle ability = unit["ability"];
            if (py::isinstance<py::str>(ability)) ability_text = text_value(ability);
            else if (py::isinstance<py::dict>(ability)) {
                py::dict d = py::reinterpret_borrow<py::dict>(ability);
                for (const char* key : {"description", "desc", "name", "effect"}) {
                    if (d.contains(key) && py::isinstance<py::str>(d[key])) {
                        ability_text = text_value(d[key]); break;
                    }
                }
            }
        }
        if (ability_text.empty()) {
            for (const char* key : {"ability_description", "ability_desc", "description"}) {
                if (unit.contains(key) && py::isinstance<py::str>(unit[key])) {
                    ability_text = text_value(unit[key]); break;
                }
            }
        }
        const double hp = numeric("max_hp", numeric("hp", 0.0));
        const double ad = numeric("attack_damage", numeric("ad", 0.0));
        const double mr = numeric("magic_resist", numeric("mr", 0.0));
        tft::CombatProfileInput input{ability_text, numeric("attack_range"), numeric("attack_speed"),
            ad, numeric("armor"), mr, hp, numeric("max_mana")};
        const auto p = tft::CombatProfileEngine::build_profile(input);
        const int role = static_cast<int>(p.role);
        py::dict out;
        out["role"] = role;
        out["role_name"] = std::array<const char*,5>{"tank","carry","support","fighter","assassin"}[role];
        out["frontline"] = p.frontline();
        out["backline"] = p.backline();
        out["is_tank"] = role == 0;
        out["is_carry"] = role == 1;
        out["is_support"] = role == 2;
        out["is_fighter"] = role == 3;
        out["is_assassin"] = role == 4;
        out["attack_range"] = p.attack_range;
        out["attack_speed"] = p.attack_speed;
        out["attack_damage"] = p.attack_damage;
        out["armor"] = p.armor;
        out["magic_resist"] = p.magic_resist;
        out["max_hp"] = p.max_hp;
        out["max_mana"] = p.max_mana;
        return out;
    });
    module.def("combat_profile_get_role", [](py::object unit) {
        if (unit.is_none()) return 3;
        py::dict d = py::cast<py::dict>(unit);
        auto p = py::cast<py::dict>(py::module_::import("tft_engine").attr("combat_profile_get_profile")(d));
        return py::cast<int>(p["role"]);
    });
    module.def("combat_profile_is_frontline", [](py::object unit) {
        if (unit.is_none()) return true;
        const int role = py::cast<int>(py::module_::import("tft_engine").attr("combat_profile_get_role")(unit));
        return tft::CombatProfileEngine::is_frontline(static_cast<tft::ProfileRole>(role));
    });
    module.def("combat_profile_is_backline", [](py::object unit) {
        if (unit.is_none()) return false;
        const int role = py::cast<int>(py::module_::import("tft_engine").attr("combat_profile_get_role")(unit));
        return tft::CombatProfileEngine::is_backline(static_cast<tft::ProfileRole>(role));
    });
    module.def("combat_profile_build_combat_input", [](py::dict unit) {
        auto numeric = [&unit](const char* key, double fallback = 0.0) {
            if (!unit.contains(key) || unit[key].is_none()) return fallback;
            try { return py::cast<double>(unit[key]); } catch (...) { return fallback; }
        };
        auto identifier = [&unit]() -> py::object {
            for (const char* key : {"id", "champion_id", "apiName", "characterName"})
                if (unit.contains(key) && !unit[key].is_none()) return py::reinterpret_borrow<py::object>(unit[key]);
            return py::none();
        };
        py::dict profile = py::cast<py::dict>(
            py::module_::import("tft_engine").attr("combat_profile_get_profile")(unit));
        py::dict out;
        out["id"] = identifier();
        int star = 1;
        try { if (unit.contains("star")) star = py::cast<int>(unit["star"]); } catch (...) {}
        out["star"] = star;
        out["hp"] = numeric("hp", py::cast<double>(profile["max_hp"]));
        out["max_hp"] = profile["max_hp"];
        out["mana"] = numeric("mana");
        out["max_mana"] = profile["max_mana"];
        out["attack_damage"] = profile["attack_damage"];
        out["attack_speed"] = profile["attack_speed"];
        out["armor"] = profile["armor"];
        out["magic_resist"] = profile["magic_resist"];
        out["attack_range"] = profile["attack_range"];
        out["role"] = profile["role"];
        return out;
    });

    // PositioningManager.py parity API. Boards are vectors of role IDs:
    // -1 = empty; 0 tank, 1 carry, 2 support, 3 fighter, 4 assassin.
    module.def("positioning_is_valid_position", &tft::PositioningEngine::is_valid_position);
    module.def("positioning_position_to_row_col", [](int p) { auto v=tft::PositioningEngine::position_to_row_col(p); return py::make_tuple(v.first,v.second); });
    module.def("positioning_row_col_to_position", &tft::PositioningEngine::row_col_to_position);
    module.def("positioning_get_neighbors", &tft::PositioningEngine::get_neighbors, py::arg("position"), py::arg("include_diagonal")=true);
    module.def("positioning_evaluate_unit_placement", &tft::PositioningEngine::evaluate_unit_placement, py::arg("board"), py::arg("position"), py::arg("candidate_role")=-2);
    module.def("positioning_evaluate_protection", &tft::PositioningEngine::evaluate_protection);
    module.def("positioning_evaluate_board_positioning", &tft::PositioningEngine::evaluate_board_positioning);
    module.def("positioning_find_best_position", [](const std::vector<int>& board,int role,const std::vector<int>& candidates) { auto v=tft::PositioningEngine::find_best_position(board,role,candidates); return py::make_tuple(v.first,v.second); }, py::arg("board"),py::arg("role"),py::arg("candidate_positions")=std::vector<int>{});
    module.def("positioning_find_best_swap", [](const std::vector<int>& board,int source,const std::vector<int>& candidates) { auto v=tft::PositioningEngine::find_best_swap(board,source,candidates); return py::make_tuple(v.first,v.second); }, py::arg("board"),py::arg("source_position"),py::arg("candidate_positions")=std::vector<int>{});
    module.def("positioning_is_board_stable", &tft::PositioningEngine::is_board_stable, py::arg("board"),py::arg("tolerance")=0.01);
    module.def("positioning_get_normalized_score", &tft::PositioningEngine::get_normalized_positioning_score);
}
