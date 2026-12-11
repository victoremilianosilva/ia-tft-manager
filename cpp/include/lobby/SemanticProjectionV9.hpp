#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <map>
#include <mutex>
#include <shared_mutex>
#include <set>
#include <stdexcept>
#include <string>
#include <string_view>
#include <type_traits>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

#include <nlohmann/json.hpp>

#include "lobby/TftEngine.hpp"
#include "lobby/SemanticSha256.hpp"

namespace tft::semantic_v9 {

using json = nlohmann::json;
inline constexpr std::size_t kGlobalFeatures = 72;
inline constexpr std::size_t kEntitySlots = 42;
inline constexpr std::size_t kEntityFeatures = 45;
inline constexpr std::size_t kTraitSlots = 10;
inline constexpr std::uint32_t kTraitVocab = 65536;

struct Projection {
    std::array<std::int64_t, kEntitySlots> champion_ids{};
    std::array<std::array<std::int64_t, kTraitSlots>, kEntitySlots> trait_ids{};
    std::array<bool, kEntitySlots> occupied{};
    std::array<std::string, kEntitySlots> unit_uuids{};
    std::array<std::uint64_t, kShopSlots> shop_offer_revisions{};
    json identity;
    json item_state_identity;
    std::string item_catalog_sha256;
    std::string sha256;
};

inline std::uint32_t trait_id(std::string_view trait) {
    // Trait IDs are catalog-static. Memoize each canonical name so projecting
    // the same trait for multiple units/players does not repeat SHA-256 work.
    static std::shared_mutex cache_mutex;
    static std::unordered_map<std::string, std::uint32_t> cache;
    const auto key = std::string(trait);
    {
        std::shared_lock<std::shared_mutex> lock(cache_mutex);
        const auto found = cache.find(key);
        if (found != cache.end()) return found->second;
    }
    // Serialize cold misses after the shared lookup so concurrent first
    // projections of the same trait do not repeat SHA-256 and hex parsing.
    std::unique_lock<std::shared_mutex> lock(cache_mutex);
    const auto cached = cache.find(key);
    if (cached != cache.end()) return cached->second;

    const auto digest = tft::semantic::sha256_hex(trait);
    const auto id = static_cast<std::uint32_t>(
        std::stoul(digest.substr(0, 8), nullptr, 16)) % kTraitVocab + 1;
    return cache.emplace(key, id).first->second;
}

inline json strings_json(const std::vector<std::string>& values) {
    return values;
}
inline json int_json(const std::vector<std::int32_t>& values) {
    return values;
}
template <std::size_t R, std::size_t C>
inline json matrix_json(const std::array<std::array<float, C>, R>& values) {
    json result = json::array();
    for (const auto& row : values) { json converted = json::array(); for (const auto value : row) converted.push_back(static_cast<double>(value)); result.push_back(std::move(converted)); }
    return result;
}
template <typename T, std::size_t N>
inline void append(std::vector<double>& out, const std::array<T, N>& values) {
    for (const auto value : values) out.push_back(static_cast<double>(value));
}
template <std::size_t R, std::size_t C>
inline void append(std::vector<double>& out, const std::array<std::array<float, C>, R>& values) {
    for (const auto& row : values) append(out, row);
}
inline void append(std::vector<double>& out, const std::array<float, 10>& values) {
    for (const auto value : values) out.push_back(static_cast<double>(value));
}
inline double normalized_feature(double value, double denominator) {
    return std::min(value / denominator, 1.0);
}
inline double nonnegative(std::int32_t value) {
    return static_cast<double>(std::max(value, 0));
}
template <typename Rows>
inline json priority_json(const Rows& rows) {
    json out = json::array();
    for (const auto& row : rows) {
        out.push_back({
            {"champion_internal_id", row.champion_internal_id},
            {"priority", row.priority},
            {"intent", row.intent},
            {"relation", row.relation},
            {"confidence", row.confidence},
            {"target_star", row.target_star},
            {"sale_restricted", row.sale_restricted}
        });
    }
    return out;
}
template <typename Rows>
inline json opportunity_json(const Rows& rows) {
    json out = json::array();
    for (const auto& row : rows) {
        out.push_back({
            {"champion_internal_id", row.champion_internal_id},
            {"value", row.value},
            {"uncertainty", row.uncertainty},
            {"horizon_rounds", row.horizon_rounds},
            {"source", row.source},
            {"forgone_candidate_id", row.forgone_candidate_id},
            {"value_basis", row.value_basis}
        });
    }
    return out;
}
template <typename Rows>
inline json equipped_json(const Rows& rows) {
    json out = json::array();
    for (const auto& row : rows) {
        out.push_back({
            {"unit_uuid", row.unit_uuid},
            {"location", row.location},
            {"slot", row.slot},
            {"catalog_id", row.catalog_id}
        });
    }
    return out;
}

template <typename PlayerSnapshot>
inline std::string item_catalog_fingerprint(const PlayerSnapshot& state) {
    // The component IDs and recipe feature matrix describe the immutable item
    // catalog for this snapshot. Build a compact binary cache key so the
    // canonical JSON/SHA-256 fingerprint is computed once per catalog value,
    // not once per player projection.
    std::string key;
    const auto append_size = [&](std::size_t value) {
        key.append(reinterpret_cast<const char*>(&value), sizeof(value));
    };
    append_size(state.item_component_catalog.size());
    for (const auto& component : state.item_component_catalog) {
        append_size(component.size());
        key.append(component);
    }
    for (const auto& row : state.item_recipe_features) {
        for (const auto value : row)
            key.append(reinterpret_cast<const char*>(&value), sizeof(value));
    }

    static std::shared_mutex cache_mutex;
    static std::unordered_map<std::string, std::string> cache;
    {
        std::shared_lock<std::shared_mutex> lock(cache_mutex);
        const auto found = cache.find(key);
        if (found != cache.end()) return found->second;
    }

    // Recheck after upgrading to exclusive ownership. Keep the miss path
    // inside the lock so concurrent first projections of the same catalog do
    // not each allocate/serialize the same JSON payload and hash it.
    std::unique_lock<std::shared_mutex> lock(cache_mutex);
    const auto cached = cache.find(key);
    if (cached != cache.end()) return cached->second;

    json recipe = json::array();
    for (const auto& row : state.item_recipe_features)
        for (const auto value : row) recipe.push_back(static_cast<double>(value));
    const json catalog_payload = {
        {"component_ids", state.item_component_catalog},
        {"recipe_features", recipe}
    };
    const auto fingerprint = tft::semantic::sha256_hex(
        catalog_payload.dump(-1, ' ', false));
    return cache.emplace(std::move(key), fingerprint).first->second;
}

// Keep the v9 encoder independent from the audit transport type. Any native
// projection source must expose only the fields consumed below; this lets the
// Engine publish a compact carrier without changing the canonical encoder.
template <typename Snapshot>
inline Projection project_player(
    const Snapshot& snapshot,
    std::size_t lobby_index,
    std::size_t player_index,
    const std::map<std::string, std::int32_t>& catalog,
    std::vector<double>& numeric,
    const std::vector<std::int32_t>* catalog_internal_ids = nullptr,
    const std::string* shared_item_catalog_fingerprint = nullptr,
    const Snapshot* shared_item_catalog_source = nullptr,
    std::unordered_map<std::string, std::uint32_t>* shared_trait_ids = nullptr
) {
    if (player_index >= kPlayersPerLobby) throw std::out_of_range("semantic player index");
    const auto& state = snapshot.players[player_index];
    if (shared_item_catalog_fingerprint != nullptr) {
        if (shared_item_catalog_source == nullptr ||
            state.item_component_catalog != shared_item_catalog_source->players[0].item_component_catalog ||
            state.item_recipe_features != shared_item_catalog_source->players[0].item_recipe_features) {
            throw std::runtime_error("semantic item catalog diverges within projection batch");
        }
    }
    const auto& strategic = state.strategic_state;
    if (state.player_id < 0 || strategic.player_id != state.player_id)
        throw std::runtime_error("semantic snapshot player identity mismatch");
    if (strategic.contract_id != "tft.strategic-owner-observation" ||
        strategic.contract_version != 4 ||
        strategic.producer != "TFTEngine::get_audit_snapshot" ||
        strategic.source_namespace != "tft.engine.strategic-owners")
        throw std::runtime_error("unsupported strategic owner snapshot contract");
    const auto& target_level_evidence = strategic.composition_target_level_evidence;
    if ((target_level_evidence.available_mask &
         ~CompositionTargetLevelEvidenceSnapshot::kAllFieldsMask) != 0)
        throw std::runtime_error("semantic target-level evidence mask contains unknown fields");
    if (strategic.composition_target_level_evidence_current &&
        !strategic.composition_target_level_valid)
        throw std::runtime_error("semantic target-level evidence cannot be current without a selected plan");
    if (strategic.composition_target_level_previous > 0 &&
        strategic.composition_target_level_revision_reason.empty())
        throw std::runtime_error("semantic target-level revision is missing its rationale");
    if (strategic.composition_target_level_valid &&
        strategic.composition_target_level_previous > 0 &&
        strategic.composition_target_level_previous == strategic.composition_target_level)
        throw std::runtime_error("semantic target-level revision did not change the target");
    if (strategic.composition_target_level_valid) {
        if (!strategic.active_composition_valid ||
            strategic.composition_target_level < 1 ||
            strategic.composition_target_level > 10 ||
            strategic.composition_target_level_plan_version == 0 ||
            strategic.composition_target_level_composition_version == 0 ||
            strategic.composition_target_level_composition_version !=
                strategic.active_composition_version ||
            strategic.composition_target_level_composition_id != strategic.active_composition_id ||
            strategic.composition_target_level_selected_round == 0 ||
            strategic.composition_target_level_selected_round > snapshot.round ||
            strategic.composition_target_level_reason.empty() ||
            strategic.composition_target_level_provenance != "native.composition-target-level.v1")
            throw std::runtime_error("semantic composition target-level plan is invalid or detached");
        if (strategic.composition_target_level_evidence_current) {
            if (target_level_evidence.available_mask !=
                    CompositionTargetLevelEvidenceSnapshot::kAllFieldsMask ||
                target_level_evidence.round != snapshot.round ||
                target_level_evidence.stage != snapshot.stage ||
                target_level_evidence.current_level != state.level ||
                target_level_evidence.gold != state.gold ||
                !std::isfinite(target_level_evidence.hp) ||
                std::abs(target_level_evidence.hp - state.hp) > 1e-6 ||
                !std::isfinite(target_level_evidence.board_strength) ||
                target_level_evidence.main_carry_cost < 1 ||
                target_level_evidence.main_carry_cost > 5 ||
                !target_level_evidence.main_carry_available ||
                target_level_evidence.target_unit_count == 0 ||
                target_level_evidence.available_target_units >
                    target_level_evidence.target_unit_count ||
                target_level_evidence.target_unit_cost_total <= 0)
                throw std::runtime_error("semantic target-level evidence is incomplete or detached");
        }
    } else if (strategic.composition_target_level != 0) {
        throw std::runtime_error("semantic unavailable target level must not contain a numeric target");
    }

    if (snapshot.engine_instance_id.empty() || snapshot.stage < 1 || snapshot.stage > 7 ||
        snapshot.round > 50 || state.hp < 0.0 || state.hp > 100.0 || state.damage_taken < 0.0 ||
        strategic.episode_id != snapshot.episode_id ||
        strategic.player_decision_sequence != snapshot.player_decision_sequences[player_index] ||
        strategic.round != snapshot.round)
        throw std::runtime_error("semantic snapshot contains invalid or misaligned lobby/player facts");
    if (state.wins < 0 || state.losses < 0 || state.gold < 0 || state.level < 0 || state.xp < 0 ||
        state.win_streak < 0 || state.loss_streak < 0 || state.gold_before_interest < 0 ||
        state.interest_if_resolved_now < 0 || state.board_exposed_carries < 0 ||
        state.board_frontline_count < 0 || state.board_isolated_frontline_count < 0 ||
        state.board_important_bench_units_unplayed < 0 || state.board_frontline_lane_count < 0 ||
        state.board_exposed_main_carries < 0 || state.board_fragile_frontline_count < 0 ||
        state.board_missing_frontline_count < 0 || state.board_missing_backline_count < 0 ||
        state.board_active_trait_count < 0 || state.board_exposed_carries > 28 ||
        state.board_frontline_count > 28 || state.board_isolated_frontline_count > 28 ||
        state.board_important_bench_units_unplayed > 9 || state.board_frontline_lane_count > 7 ||
        state.board_exposed_main_carries > 28 || state.board_fragile_frontline_count > 28 ||
        state.board_missing_frontline_count > 28 || state.board_missing_backline_count > 28 ||
        state.board_active_trait_count > 28)
        throw std::runtime_error("semantic snapshot counters are outside native ranges");
    if (state.placement && (*state.placement < 1 || *state.placement > 8))
        throw std::runtime_error("semantic placement is outside the native lobby range");
    if (state.opponent_id && (*state.opponent_id < 0 || *state.opponent_id >= static_cast<std::int32_t>(kPlayersPerLobby) ||
        *state.opponent_id == state.player_id))
        throw std::runtime_error("semantic opponent identity is outside the native lobby");

    const auto validate_id_list = [](const std::vector<std::int32_t>& values, const char* field) {
        std::unordered_set<std::int32_t> unique;
        unique.reserve(values.size());
        for (const auto value : values) {
            if (value < 0 || !unique.insert(value).second)
                throw std::runtime_error(std::string("invalid or duplicate semantic IDs in ") + field);
        }
        return unique;
    };
    const auto active = validate_id_list(strategic.active_unit_ids, "active_unit_ids");
    const auto core = validate_id_list(strategic.active_core_unit_ids, "active_core_unit_ids");
    const auto direction = validate_id_list(strategic.direction_reference_unit_ids, "direction_reference_unit_ids");
    const auto pivot = validate_id_list(strategic.pivot_reference_unit_ids, "pivot_reference_unit_ids");
    const auto selected = validate_id_list(strategic.lineup_selected_unit_ids, "lineup_selected_unit_ids");
    const auto entry = validate_id_list(strategic.lineup_entry_unit_ids, "lineup_entry_unit_ids");
    const auto exit = validate_id_list(strategic.lineup_exit_unit_ids, "lineup_exit_unit_ids");
    const auto deferred = validate_id_list(strategic.lineup_deferred_unit_ids, "lineup_deferred_unit_ids");
    if (!std::all_of(core.begin(), core.end(), [&](const auto id) { return active.contains(id); }) ||
        (!strategic.active_composition_valid && !active.empty()) ||
        (!strategic.direction_valid && !direction.empty()) ||
        (!strategic.pivot_candidate_valid && !pivot.empty()))
        throw std::runtime_error("semantic strategic membership diverges from owner validity");
    if (strategic.active_composition_valid &&
        (strategic.active_composition_id.empty() || strategic.active_composition_version == 0))
        throw std::runtime_error("semantic active composition identity/version is incomplete");
    if (strategic.direction_valid && strategic.direction_identity.empty())
        throw std::runtime_error("semantic direction identity is incomplete");
    if (strategic.pivot_candidate_valid &&
        (strategic.pivot_candidate_identity.empty() || strategic.pivot_target_composition_identity.empty() ||
         strategic.pivot_source_composition_version == 0))
        throw std::runtime_error("semantic pivot identity/version is incomplete");
    if (strategic.strategic_refresh_failed != !strategic.strategic_refresh_failure_reason.empty())
        throw std::runtime_error("semantic strategic refresh failure flag/reason mismatch");
    if (strategic.planner_outputs_valid) {
        if (strategic.planner_output_sequence != strategic.strategic_context_sequence)
            throw std::runtime_error("semantic planner outputs are not bound to the strategic context sequence");
    } else if (!strategic.unit_priorities.empty() || !selected.empty() || !entry.empty() ||
               !exit.empty() || !deferred.empty()) {
        throw std::runtime_error("unavailable semantic planner outputs contain priority or lineup rows");
    }

    using PriorityRow = typename std::decay_t<decltype(strategic.unit_priorities)>::value_type;
    std::unordered_map<std::int32_t, PriorityRow> priorities;
    priorities.reserve(strategic.unit_priorities.size());
    for (const auto& row : strategic.unit_priorities) {
        if (row.champion_internal_id < 0 || row.priority < 0 || row.intent < 0 || row.intent > 6 ||
            row.target_star < 0 || row.target_star > 3 || !std::isfinite(row.confidence) ||
            row.confidence < 0.0 || row.confidence > 1.0 ||
            !priorities.emplace(row.champion_internal_id, row).second)
            throw std::runtime_error("invalid or duplicate semantic unit priority");
    }
    using OpportunityRow = typename std::decay_t<decltype(strategic.opportunity_costs)>::value_type;
    std::unordered_map<std::int32_t, OpportunityRow> opportunities;
    opportunities.reserve(strategic.opportunity_costs.size());
    for (const auto& row : strategic.opportunity_costs) {
        if (row.champion_internal_id < 0 || !std::isfinite(row.value) || row.value < 0.0 ||
            !std::isfinite(row.uncertainty) || row.uncertainty < 0.0 || row.uncertainty >= 1.0 ||
            row.horizon_rounds == 0 || row.source != "same_snapshot_competing_alternative.v1" ||
            (row.value_basis != "contextual_action_score.v1" &&
             row.value_basis != "native_board_contribution.v1") ||
            row.forgone_candidate_id.empty() ||
            !opportunities.emplace(row.champion_internal_id, row).second)
            throw std::runtime_error("invalid or duplicate semantic opportunity cost evidence");
    }
    if (strategic.opportunity_cost_available != !opportunities.empty())
        throw std::runtime_error("semantic opportunity cost availability diverges from evidence rows");

    const auto validate_feature_values = [](const auto& values, const char* field) {
        const auto validate_one = [&](float value) {
            if (!std::isfinite(value) || value < 0.0f || value > 1.0f)
                throw std::runtime_error(std::string("semantic item feature outside [0, 1]: ") + field);
        };
        for (const auto& value : values) {
            if constexpr (std::is_arithmetic_v<std::decay_t<decltype(value)>>) {
                validate_one(static_cast<float>(value));
            } else {
                for (const auto nested : value) validate_one(static_cast<float>(nested));
            }
        }
    };
    validate_feature_values(state.item_component_features, "item_component_features");
    validate_feature_values(state.item_inventory_features, "item_inventory_features");
    validate_feature_values(state.item_recipe_features, "item_recipe_features");
    validate_feature_values(state.item_inventory_target_fit, "item_inventory_target_fit");
    validate_feature_values(state.item_recipe_target_fit, "item_recipe_target_fit");
    validate_feature_values(state.pending_anvil_option_features, "pending_anvil_option_features");
    const auto validate_strings = [](const std::vector<std::string>& values, const char* field) {
        for (const auto& value : values)
            if (value.empty()) throw std::runtime_error(std::string("empty semantic item identity in ") + field);
    };
    validate_strings(state.item_components, "item_components");
    validate_strings(state.item_inventory, "item_inventory");
    validate_strings(state.item_component_catalog, "item_component_catalog");
    validate_strings(state.pending_anvil_options, "pending_anvil_options");
    if (state.item_component_catalog.size() != 10)
        throw std::runtime_error("semantic item component catalog must contain ten unique ordered IDs");
    {
        std::unordered_set<std::string> unique_catalog_ids;
        unique_catalog_ids.reserve(state.item_component_catalog.size());
        for (const auto& item_id : state.item_component_catalog) {
            if (!unique_catalog_ids.insert(item_id).second)
                throw std::runtime_error("semantic item component catalog must contain ten unique ordered IDs");
        }
    }
    if (state.item_inventory.size() > 9 || state.pending_anvil_options.size() > 9)
        throw std::runtime_error("semantic item inventory/anvil options exceed canonical slots");
    if (state.pending_anvil) {
        if (state.pending_anvil_sequence == 0 || (state.pending_anvil_kind != 0 && state.pending_anvil_kind != 1) ||
            state.pending_anvil_options.empty())
            throw std::runtime_error("semantic pending anvil lacks sequence, kind or options");
        if (state.pending_anvil_kind == 0 &&
            std::any_of(state.pending_anvil_options.begin(), state.pending_anvil_options.end(),
                [&](const auto& option) {
                    return std::find(state.item_component_catalog.begin(), state.item_component_catalog.end(), option) ==
                        state.item_component_catalog.end();
                }))
            throw std::runtime_error("semantic component anvil option is absent from its catalog");
    } else if (state.pending_anvil_sequence != 0 || state.pending_anvil_kind != -1 ||
               !state.pending_anvil_options.empty()) {
        throw std::runtime_error("non-pending semantic anvil retains pending state");
    }

    Projection result;
    numeric.clear();
    std::unordered_set<std::int32_t> target;
    target.reserve(selected.size() + entry.size() + deferred.size());
    target.insert(selected.begin(), selected.end());
    target.insert(entry.begin(), entry.end());
    target.insert(deferred.begin(), deferred.end());

    using CopyProgressRow = typename std::decay_t<decltype(strategic.unit_copy_progress)>::value_type;
    std::unordered_map<std::int32_t, CopyProgressRow> progress;
    progress.reserve(strategic.unit_copy_progress.size());
    for (const auto& row : strategic.unit_copy_progress) {
        if (row.champion_internal_id < 0 || row.highest_star < 1 || row.highest_star > 3 ||
            row.owned_copy_equivalent < 1 || row.owned_copy_equivalent > 9 ||
            row.copies_toward_next_star < 0 || row.copies_toward_next_star > 2 ||
            (row.highest_star == 3 && row.copies_toward_next_star != 0) ||
            !progress.emplace(row.champion_internal_id, row).second)
            throw std::runtime_error("invalid or duplicate semantic unit copy progress");
    }
    std::int32_t board_count = 0, bench_count = 0;
    for (const auto& unit : state.board) board_count += unit.occupied ? 1 : 0;
    for (const auto& unit : state.bench) bench_count += unit.occupied ? 1 : 0;
    const auto placement = state.placement.value_or(0);
    const auto level = std::max(state.level, 0);

    auto& g = numeric;

    g.push_back(static_cast<double>(state.hp / 100.0));
    g.push_back(static_cast<double>(state.damage_taken / 100.0));
    g.push_back(state.alive ? 1.0f : 0.0f);
    g.push_back(nonnegative(state.wins) / 100.0f);
    g.push_back(nonnegative(state.losses) / 100.0f);
    g.push_back(nonnegative(state.gold) / 200.0f);
    g.push_back(nonnegative(state.level) / 10.0f);
    g.push_back(nonnegative(state.xp) / 10.0f);
    g.push_back(nonnegative(state.win_streak) / 10.0f);
    g.push_back(nonnegative(state.loss_streak) / 10.0f);
    g.push_back(nonnegative(state.gold_before_interest) / 200.0f);
    g.push_back(nonnegative(state.interest_if_resolved_now) / 5.0f);
    g.push_back(state.placement ? static_cast<double>(placement) / 8.0f : 0.0f);
    g.push_back(state.placement ? 1.0f : 0.0f);
    g.push_back(state.opponent_id ? 1.0f : 0.0f);
    g.push_back(static_cast<double>(snapshot.stage) / 7.0f);
    g.push_back(static_cast<double>(snapshot.round) / 50.0f);
    g.push_back(strategic.active_composition_valid ? 1.0f : 0.0f);
    g.push_back(strategic.direction_valid ? 1.0f : 0.0f);
    g.push_back(strategic.pivot_candidate_valid ? 1.0f : 0.0f);
    g.push_back(strategic.opportunity_cost_available ? 1.0f : 0.0f);
    g.push_back(static_cast<double>(std::min<std::size_t>(level > board_count ? level - board_count : 0, 9)) / 9.0f);
    g.push_back(static_cast<double>(9 - bench_count) / 9.0f);
    g.push_back(static_cast<double>(std::min<std::uint32_t>(state.actions_taken_this_round, 10)) / 10.0f);
    for (const auto age : state.board_move_age)
        g.push_back(static_cast<double>(std::min<std::uint32_t>(age, 10)) / 10.0f);
    g.push_back(strategic.planner_outputs_valid ? 1.0f : 0.0f);
    g.push_back(strategic.strategic_refresh_failed ? 1.0f : 0.0f);
    g.push_back(static_cast<double>(state.board_quality_score));
    g.push_back(static_cast<double>(state.board_positional_score));
    g.push_back(static_cast<double>(state.board_structural_score));
    g.push_back(static_cast<double>(state.board_exposed_carries) / 9.0f);
    g.push_back(static_cast<double>(state.board_frontline_count) / 9.0f);
    g.push_back(static_cast<double>(state.board_isolated_frontline_count) / 9.0f);
    g.push_back(static_cast<double>(state.board_important_bench_units_unplayed) / 9.0f);
    g.push_back(static_cast<double>(state.board_frontline_lane_count) / 7.0f);
    g.push_back(static_cast<double>(state.board_exposed_main_carries) / 9.0f);
    g.push_back(static_cast<double>(state.board_fragile_frontline_count) / 9.0f);
    g.push_back(static_cast<double>(state.board_missing_frontline_count) / 9.0f);
    g.push_back(static_cast<double>(state.board_missing_backline_count) / 9.0f);
    g.push_back(static_cast<double>(state.board_active_trait_count) / 28.0f);
    g.push_back(static_cast<double>(state.board_strategic_fit_score));
    g.push_back(static_cast<double>(state.board_unit_quality_score));
    g.push_back(static_cast<double>(state.board_trait_coherence_score));
    const bool target_level_feature_valid = strategic.composition_target_level_valid &&
        strategic.composition_target_level_evidence_current;
    g.push_back(target_level_feature_valid ? 1.0 : 0.0);
    g.push_back(target_level_feature_valid
        ? static_cast<double>(strategic.composition_target_level) / 10.0 : 0.0);
    if (g.size() != kGlobalFeatures) throw std::runtime_error("semantic global v9 layout mismatch");

    std::unordered_set<std::string> observed_uuids;
    observed_uuids.reserve(kEntitySlots);
    std::unordered_set<std::int32_t> observed_owned_ids;
    observed_owned_ids.reserve(kBoardSlots + kBenchSlots);
    // Trait IDs are reused across the complete projection batch when a shared cache is supplied.
    std::unordered_map<std::string, std::uint32_t> local_trait_ids;
    auto& projected_trait_ids = shared_trait_ids ? *shared_trait_ids : local_trait_ids;
    if (!shared_trait_ids) projected_trait_ids.reserve(32);
    const auto projected_trait_id = [&](const std::string& trait) {
        const auto found = projected_trait_ids.find(trait);
        if (found != projected_trait_ids.end()) return found->second;
        const auto id = trait_id(trait);
        projected_trait_ids.emplace(trait, id);
        return id;
    };

    auto project_group = [&](const auto& units, std::size_t offset, bool shop) {
        for (std::size_t slot = 0; slot < units.size(); ++slot) {
            const auto& unit = units[slot];
            const auto entity_index = offset + slot;
            result.occupied[entity_index] = unit.occupied;
            result.unit_uuids[entity_index] = unit.uuid;
            if (!unit.occupied) {
                if (!unit.uuid.empty()) throw std::runtime_error("empty semantic entity retains a physical UUID");
                g.insert(g.end(), kEntityFeatures, 0.0f);
                result.champion_ids[entity_index] = 0;
                continue;
            }
            if (unit.uuid.empty()) throw std::runtime_error("occupied semantic entity has no physical UUID");
            if (!observed_uuids.insert(unit.uuid).second)
                throw std::runtime_error("duplicate physical UUID in semantic player slots");
            if (unit.champion_id.empty()) throw std::runtime_error("occupied semantic entity has no champion identity");
            if (std::any_of(unit.item_ids.begin(), unit.item_ids.end(), [](const auto& value) { return value.empty(); }) ||
                std::any_of(unit.trait_names.begin(), unit.trait_names.end(), [](const auto& value) { return value.empty(); }))
                throw std::runtime_error("semantic entity contains an empty item or trait identity");
            if (unit.trait_names.size() > 1) {
                std::unordered_set<std::string> unique_traits;
                unique_traits.reserve(unit.trait_names.size());
                for (const auto& trait : unit.trait_names) {
                    if (!unique_traits.insert(trait).second)
                        throw std::runtime_error("semantic entity contains duplicate traits");
                }
            }
            if (unit.star < 1 || unit.star > 3 || unit.cost < 1 || unit.cost > 5)
                throw std::runtime_error("occupied semantic entity has invalid star/cost");
            const auto found = catalog.find(unit.champion_id);
            if (found != catalog.end() && unit.champion_internal_id >= 0 && found->second != unit.champion_internal_id)
                throw std::runtime_error("native champion identity diverges from loaded catalog");
            const bool champion_valid = found != catalog.end() &&
                unit.champion_internal_id >= 0 && found->second == unit.champion_internal_id;
            const auto native_id = champion_valid ? unit.champion_internal_id : -1;
            const auto copy = progress.find(native_id);
            if (!shop && native_id >= 0) {
                observed_owned_ids.insert(native_id);
                if (copy == progress.end())
                    throw std::runtime_error("native UnitCopyProgress is missing an owned champion");
            }
            const auto copies = copy == progress.end() ? 0 : copy->second.owned_copy_equivalent;
            const auto toward = copy == progress.end() ? 0 : copy->second.copies_toward_next_star;
            const auto star = std::max(unit.star, 0);
            const auto cost = std::max(unit.cost, 0);
            g.insert(g.end(), {
                1.0f, static_cast<double>(star) / 3.0f, static_cast<double>(cost) / 5.0f,
                static_cast<double>(std::min<std::size_t>(unit.item_ids.size(), 9)) / 9.0f,
                static_cast<double>(std::min<std::size_t>(unit.trait_names.size(), 10)) / 10.0f,
                champion_valid ? 1.0f : 0.0f,
                native_id >= 0 && active.contains(native_id) ? 1.0f : 0.0f,
                native_id >= 0 && core.contains(native_id) ? 1.0f : 0.0f,
                native_id >= 0 && direction.contains(native_id) ? 1.0f : 0.0f,
                native_id >= 0 && pivot.contains(native_id) ? 1.0f : 0.0f,
                static_cast<double>(std::min(copies, 9)) / 9.0f,
                static_cast<double>(toward) / 2.0f
            });
            std::array<double, 17> target_profile{};
            if (!shop) {
                if (unit.role < 0 || unit.role > 4) throw std::runtime_error("semantic target role out of range");
                const auto role = unit.role;
                if (std::min({unit.attack_damage, unit.attack_speed, unit.max_health, unit.armor, unit.magic_resist}) < 0.0)
                    throw std::runtime_error("semantic target profile contains negative stats");
                const bool on_board = offset == 0;
                target_profile[0] = 1.0f;
                target_profile[1] = on_board ? 1.0f : 0.0f;
                target_profile[2] = on_board ? 0.0f : 1.0f;
                target_profile[3] = static_cast<double>(star) / 3.0f;
                target_profile[4 + role] = 1.0f;
                target_profile[9] = on_board && slot / 7 <= 1 ? 1.0f : 0.0f;
                target_profile[10] = on_board && slot / 7 >= 2 ? 1.0f : 0.0f;
                target_profile[11] = unit.attack_damage <= 0.0 ? 0.0f : normalized_feature(static_cast<double>(unit.attack_damage), 200.0f);
                target_profile[12] = unit.attack_speed <= 0.0 ? 0.0f : normalized_feature(static_cast<double>(unit.attack_speed), 2.0f);
                target_profile[13] = unit.max_health <= 0.0 ? 0.0f : normalized_feature(static_cast<double>(unit.max_health), 2000.0f);
                target_profile[14] = unit.armor <= 0.0 ? 0.0f : normalized_feature(static_cast<double>(unit.armor), 150.0f);
                target_profile[15] = unit.magic_resist <= 0.0 ? 0.0f : normalized_feature(static_cast<double>(unit.magic_resist), 150.0f);
                target_profile[16] = static_cast<double>(std::min<std::size_t>(unit.item_ids.size(), 3)) / 3.0f;
            }
            append(g, target_profile);
            if (unit.trait_names.size() > kTraitSlots) throw std::runtime_error("semantic trait slot overflow");
            for (std::size_t trait_slot = 0; trait_slot < unit.trait_names.size(); ++trait_slot) {
                const auto id = projected_trait_id(unit.trait_names[trait_slot]);
                result.trait_ids[entity_index][trait_slot] = static_cast<std::int64_t>(id);
                g.push_back(static_cast<double>(id) / static_cast<double>(kTraitVocab));
            }
            g.insert(g.end(), kTraitSlots - unit.trait_names.size(), 0.0f);
            const auto p = priorities.find(native_id);
            const auto o = opportunities.find(native_id);
            g.push_back(p == priorities.end() ? 0.0f : static_cast<double>(std::min(p->second.priority, 100)) / 100.0f);
            g.push_back(p == priorities.end() ? 1.0f : static_cast<double>(p->second.intent) / 6.0f);
            g.push_back(native_id >= 0 && selected.contains(native_id) ? 1.0f : 0.0f);
            g.push_back(native_id >= 0 && target.contains(native_id) ? 1.0f : 0.0f);
            g.push_back(o == opportunities.end() ? 0.0f : static_cast<double>(std::min(o->second.value, 100.0)) / 100.0f);
            g.push_back(o == opportunities.end() ? 0.0f : 1.0f);
            result.champion_ids[entity_index] = native_id < 0 ? 0 : static_cast<std::int64_t>(native_id) + 1;
        }
    };
    project_group(state.board, 0, false);
    project_group(state.bench, kBoardSlots, false);
    project_group(state.shop, kBoardSlots + kBenchSlots, true);
    // The binding builds this immutable reverse index once per batch and
    // shares it across every player/lobby projection. Direct C++ callers may
    // omit it; their fallback preserves the standalone API.
    std::vector<std::int32_t> local_catalog_internal_ids;
    if (catalog_internal_ids == nullptr) {
        local_catalog_internal_ids.reserve(catalog.size());
        for (const auto& [_, internal_id] : catalog)
            local_catalog_internal_ids.push_back(internal_id);
        std::sort(local_catalog_internal_ids.begin(), local_catalog_internal_ids.end());
        local_catalog_internal_ids.erase(
            std::unique(local_catalog_internal_ids.begin(), local_catalog_internal_ids.end()),
            local_catalog_internal_ids.end());
        catalog_internal_ids = &local_catalog_internal_ids;
    }
    for (const auto& row : progress) {
        if (std::binary_search(catalog_internal_ids->begin(), catalog_internal_ids->end(), row.first) &&
            !observed_owned_ids.contains(row.first))
            throw std::runtime_error("UnitCopyProgress contains a catalog champion absent from board/bench");
    }
    for (std::size_t i = 0; i < kShopSlots; ++i)
        result.shop_offer_revisions[i] = state.shop_offer_revisions[i];

    append(g, state.item_component_features);
    append(g, state.item_inventory_features);
    append(g, state.item_recipe_features);
    append(g, state.item_inventory_target_fit);
    append(g, state.item_recipe_target_fit);
    g.push_back(state.pending_anvil ? 1.0f : 0.0f);
    g.push_back(state.pending_anvil && state.pending_anvil_kind == 0 ? 1.0f : 0.0f);
    g.push_back(state.pending_anvil && state.pending_anvil_kind == 1 ? 1.0f : 0.0f);
    append(g, state.pending_anvil_option_features);
    if (g.size() != 7960) throw std::runtime_error("semantic numeric v9 dimension mismatch");
    if (!std::all_of(g.begin(), g.end(), [](double value) { return std::isfinite(value); }))
        throw std::runtime_error("semantic v9 projection contains a non-finite value");

    result.item_catalog_sha256 = shared_item_catalog_fingerprint != nullptr
        ? *shared_item_catalog_fingerprint
        : item_catalog_fingerprint(state);
    result.identity = {
        {"engine_instance_id", snapshot.engine_instance_id},
        {"episode_id", snapshot.episode_id},
        {"decision_sequence", snapshot.snapshot_sequence},
        {"player_decision_sequence", snapshot.player_decision_sequences[player_index]},
        {"player_id", state.player_id},
        {"round", snapshot.round},
        {"lobby_index", lobby_index}
    };
    result.item_state_identity = {
        {"item_components", state.item_components},
        {"item_inventory", state.item_inventory},
        {"equipped_items", equipped_json(state.equipped_items)},
        {"item_component_catalog", state.item_component_catalog},
        {"item_catalog_sha256", result.item_catalog_sha256},
        {"pending_anvil", state.pending_anvil},
        {"pending_anvil_sequence", state.pending_anvil_sequence},
        {"pending_anvil_kind", state.pending_anvil_kind},
        {"pending_anvil_options", state.pending_anvil_options}
    };
    json strategic_provenance = {
        {"contract_id", strategic.contract_id},
        {"contract_version", strategic.contract_version},
        {"strategic_context_sequence", strategic.strategic_context_sequence},
        {"active_composition_id", strategic.active_composition_id},
        {"active_composition_version", strategic.active_composition_version},
        {"composition_target_level_valid", strategic.composition_target_level_valid},
        {"composition_target_level_evidence_current", strategic.composition_target_level_evidence_current},
        {"composition_target_level_composition_id", strategic.composition_target_level_composition_id},
        {"composition_target_level", strategic.composition_target_level},
        {"composition_target_level_previous", strategic.composition_target_level_previous},
        {"composition_target_level_revision_reason", strategic.composition_target_level_revision_reason},
        {"composition_target_level_plan_version", strategic.composition_target_level_plan_version},
        {"composition_target_level_composition_version", strategic.composition_target_level_composition_version},
        {"composition_target_level_selected_round", strategic.composition_target_level_selected_round},
        {"composition_target_level_reason", strategic.composition_target_level_reason},
        {"composition_target_level_provenance", strategic.composition_target_level_provenance},
        {"composition_target_level_evidence", {
            {"available_mask", strategic.composition_target_level_evidence.available_mask},
            {"round", strategic.composition_target_level_evidence.round},
            {"stage", strategic.composition_target_level_evidence.stage},
            {"current_level", strategic.composition_target_level_evidence.current_level},
            {"gold", strategic.composition_target_level_evidence.gold},
            {"hp", strategic.composition_target_level_evidence.hp},
            {"board_strength", strategic.composition_target_level_evidence.board_strength},
            {"main_carry_cost", strategic.composition_target_level_evidence.main_carry_cost},
            {"main_carry_available", strategic.composition_target_level_evidence.main_carry_available},
            {"available_target_units", strategic.composition_target_level_evidence.available_target_units},
            {"target_unit_count", strategic.composition_target_level_evidence.target_unit_count},
            {"target_unit_cost_total", strategic.composition_target_level_evidence.target_unit_cost_total}
        }},
        {"direction_identity", strategic.direction_identity},
        {"pivot_candidate_identity", strategic.pivot_candidate_identity},
        {"pivot_target_composition_identity", strategic.pivot_target_composition_identity},
        {"pivot_source_composition_version", strategic.pivot_source_composition_version},
        {"active_composition_valid", strategic.active_composition_valid},
        {"direction_valid", strategic.direction_valid},
        {"pivot_candidate_valid", strategic.pivot_candidate_valid},
        {"opportunity_cost_available", strategic.opportunity_cost_available},
        {"planner_outputs_valid", strategic.planner_outputs_valid},
        {"planner_output_sequence", strategic.planner_output_sequence},
        {"unit_priorities", priority_json(strategic.unit_priorities)},
        {"lineup_selected_unit_ids", strategic.lineup_selected_unit_ids},
        {"lineup_entry_unit_ids", strategic.lineup_entry_unit_ids},
        {"lineup_exit_unit_ids", strategic.lineup_exit_unit_ids},
        {"lineup_deferred_unit_ids", strategic.lineup_deferred_unit_ids},
        {"opportunity_costs", opportunity_json(strategic.opportunity_costs)},
        {"strategic_refresh_failed", strategic.strategic_refresh_failed},
        {"strategic_refresh_failure_reason", strategic.strategic_refresh_failure_reason}
    };
    // Keep the published identity and digest payload byte-for-byte aligned
    // with the Python v9 oracle: strategic provenance belongs to identity
    // as well as the explicit provenance digest section.
    result.identity["strategic_owner_provenance"] = strategic_provenance;
    json hash_payload = {
        {"identity", result.identity},
        {"numeric", g},
        {"champion_ids", result.champion_ids},
        {"item_state_identity", result.item_state_identity},
        {"strategic_owner_provenance", strategic_provenance}
    };
    result.sha256 = tft::semantic::sha256_hex(hash_payload.dump(-1, ' ', false));
    return result;
}

}  // namespace tft::semantic_v9
