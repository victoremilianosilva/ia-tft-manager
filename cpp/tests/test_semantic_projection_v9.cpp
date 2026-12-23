#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cmath>
#include <map>
#include <limits>
#include <memory>
#include <string>
#include <thread>
#include <vector>

#include "lobby/SemanticProjectionV9.hpp"

int main() {
    using tft::AuditSnapshot;
    using tft::semantic_v9::project_player;
    using tft::semantic_v9::Projection;

    auto snapshot = std::make_unique<AuditSnapshot>();
    snapshot->engine_instance_id = "semantic-projection-test-engine";
    snapshot->episode_id = 41;
    snapshot->snapshot_sequence = 9;
    snapshot->player_decision_sequences[0] = 7;
    snapshot->round = 12;
    snapshot->stage = 3;

    auto& player = snapshot->players[0];
    player.player_id = 0;
    player.hp = 87.5;
    player.gold = 42;
    player.level = 6;
    auto& strategic = player.strategic_state;
    strategic.player_id = 0;
    strategic.episode_id = snapshot->episode_id;
    strategic.player_decision_sequence = snapshot->player_decision_sequences[0];
    strategic.round = snapshot->round;
    strategic.active_composition_valid = true;
    strategic.active_composition_id = "composition:test";
    strategic.active_composition_version = 4;
    strategic.composition_target_level_valid = true;
    strategic.composition_target_level_evidence_current = true;
    strategic.composition_target_level_composition_id = "composition:test";
    strategic.composition_target_level = 9;
    strategic.composition_target_level_plan_version = 2;
    strategic.composition_target_level_composition_version = 4;
    strategic.composition_target_level_selected_round = 9;
    strategic.composition_target_level_reason = "test_evidence_backed_target";
    strategic.composition_target_level_provenance = "native.composition-target-level.v1";
    strategic.composition_target_level_evidence.available_mask =
        tft::CompositionTargetLevelEvidenceSnapshot::kAllFieldsMask;
    strategic.composition_target_level_evidence.round = 12;
    strategic.composition_target_level_evidence.stage = 3;
    strategic.composition_target_level_evidence.current_level = 6;
    strategic.composition_target_level_evidence.gold = 42;
    strategic.composition_target_level_evidence.hp = 87.5;
    strategic.composition_target_level_evidence.board_strength = 0.25;
    strategic.composition_target_level_evidence.main_carry_cost = 5;
    strategic.composition_target_level_evidence.main_carry_available = true;
    strategic.composition_target_level_evidence.available_target_units = 2;
    strategic.composition_target_level_evidence.target_unit_count = 2;
    strategic.composition_target_level_evidence.target_unit_cost_total = 28;
    strategic.direction_valid = true;
    strategic.direction_identity = "direction:test";
    strategic.pivot_candidate_valid = true;
    strategic.pivot_candidate_identity = "pivot:test";
    strategic.pivot_target_composition_identity = "composition:target";
    strategic.pivot_source_composition_version = 3;
    strategic.opportunity_cost_available = true;
    strategic.planner_outputs_valid = true;
    strategic.planner_output_sequence = 8;
    strategic.strategic_context_sequence = 8;

    auto& unit = player.board[0];
    unit.occupied = true;
    unit.champion_internal_id = 7;
    unit.champion_id = "TFT_TestChampion";
    unit.uuid = "physical-unit-7";
    unit.star = 1;
    unit.cost = 2;
    unit.trait_names = {"Trait_Test"};
    strategic.active_unit_ids = {7};
    strategic.active_core_unit_ids = {7};
    strategic.direction_reference_unit_ids = {7};
    strategic.pivot_reference_unit_ids = {7};
    strategic.unit_copy_progress.push_back({7, 1, 0, 1});
    strategic.unit_priorities.push_back({7, 3, 1, 80, 2, false, 0.9});
    strategic.lineup_selected_unit_ids = {7};
    strategic.lineup_entry_unit_ids = {7};
    strategic.opportunity_costs.push_back({7, 50.0, 0.1, 3, "same_snapshot_competing_alternative.v1", "candidate:2", "contextual_action_score.v1"});

    player.item_component_catalog = {
        "item:test", "component:1", "component:2", "component:3", "component:4",
        "component:5", "component:6", "component:7", "component:8", "component:9"
    };
    player.item_component_features[0] = 0.15f;
    player.item_inventory_features[0][0] = 0.25f;
    player.item_recipe_features[0][0] = 0.35f;
    player.item_inventory_target_fit[0][0] = 0.45f;
    player.item_recipe_target_fit[0][0] = 0.55f;
    player.pending_anvil = true;
    player.pending_anvil_kind = 0;
    player.pending_anvil_sequence = 5;
    player.pending_anvil_options = {"item:test"};
    player.pending_anvil_option_features[0][0] = 0.65f;

    const std::map<std::string, std::int32_t> catalog{{"TFT_TestChampion", 7}};
    struct TestProjection : Projection {
        std::vector<double> numeric;
    };
    const auto project_for_test = [&](const AuditSnapshot& input) {
        TestProjection result;
        result.numeric.reserve(7960);
        static_cast<Projection&>(result) = project_player(input, 0, 0, catalog, result.numeric);
        return result;
    };
    const auto projection = project_for_test(*snapshot);

    // Production bindings share this immutable reverse index across all
    // players/lobbies. Verify the indexed path is byte-for-byte equivalent to
    // the standalone fallback used by direct native callers.
    std::vector<std::int32_t> shared_catalog_ids;
    for (const auto& [_, internal_id] : catalog)
        shared_catalog_ids.push_back(internal_id);
    std::sort(shared_catalog_ids.begin(), shared_catalog_ids.end());
    shared_catalog_ids.erase(
        std::unique(shared_catalog_ids.begin(), shared_catalog_ids.end()),
        shared_catalog_ids.end());
    std::vector<double> indexed_numeric;
    const auto shared_item_fingerprint =
        tft::semantic_v9::item_catalog_fingerprint(snapshot->players[0]);
    const auto indexed_projection = project_player(
        *snapshot, 0, 0, catalog, indexed_numeric, &shared_catalog_ids,
        &shared_item_fingerprint, snapshot.get());
    assert(indexed_projection.sha256 == projection.sha256);
    assert(indexed_projection.item_catalog_sha256 == projection.item_catalog_sha256);
    assert(indexed_numeric == projection.numeric);
    assert(indexed_projection.champion_ids == projection.champion_ids);
    assert(indexed_projection.trait_ids == projection.trait_ids);

    auto mismatched_catalog_source = std::make_unique<AuditSnapshot>(*snapshot);
    mismatched_catalog_source->players[0].item_recipe_features[0][0] += 0.25f;
    bool rejected_catalog_mismatch = false;
    try {
        std::vector<double> ignored_numeric;
        (void)project_player(*snapshot, 0, 0, catalog, ignored_numeric,
            &shared_catalog_ids, &shared_item_fingerprint, mismatched_catalog_source.get());
    } catch (const std::runtime_error&) {
        rejected_catalog_mismatch = true;
    }
    assert(rejected_catalog_mismatch);

    // Exercise the encoder against the compact carrier independently of the
    // audit transport. This fixture adapter is test-only; production capture
    // must be populated directly by TFTEngine at the decision boundary.
    const auto carrier_for_test = [](const AuditSnapshot& input) {
        auto output = std::make_unique<tft::SemanticProjectionCarrier>();
        output->engine_instance_id = input.engine_instance_id;
        output->episode_id = input.episode_id;
        output->snapshot_sequence = input.snapshot_sequence;
        output->player_decision_sequences = input.player_decision_sequences;
        output->round = input.round;
        output->stage = input.stage;
        for (std::size_t index = 0; index < tft::kPlayersPerLobby; ++index) {
            const auto& source = input.players[index];
            auto& target = output->players[index];
            target.player_id = source.player_id;
            const auto& ss = source.strategic_state;
            auto& ts = target.strategic_state;
            ts.contract_id = ss.contract_id;
            ts.contract_version = ss.contract_version;
            ts.producer = ss.producer;
            ts.source_namespace = ss.source_namespace;
            ts.episode_id = ss.episode_id;
            ts.player_decision_sequence = ss.player_decision_sequence;
            ts.player_id = ss.player_id;
            ts.round = ss.round;
            ts.active_composition_valid = ss.active_composition_valid;
            ts.active_composition_id = ss.active_composition_id;
            ts.active_composition_version = ss.active_composition_version;
            ts.composition_target_level_valid = ss.composition_target_level_valid;
            ts.composition_target_level_evidence_current = ss.composition_target_level_evidence_current;
            ts.composition_target_level_composition_id = ss.composition_target_level_composition_id;
            ts.composition_target_level = ss.composition_target_level;
            ts.composition_target_level_previous = ss.composition_target_level_previous;
            ts.composition_target_level_revision_reason = ss.composition_target_level_revision_reason;
            ts.composition_target_level_plan_version = ss.composition_target_level_plan_version;
            ts.composition_target_level_composition_version = ss.composition_target_level_composition_version;
            ts.composition_target_level_selected_round = ss.composition_target_level_selected_round;
            ts.composition_target_level_reason = ss.composition_target_level_reason;
            ts.composition_target_level_provenance = ss.composition_target_level_provenance;
            ts.composition_target_level_evidence = ss.composition_target_level_evidence;
            ts.active_unit_ids = ss.active_unit_ids;
            ts.active_core_unit_ids = ss.active_core_unit_ids;
            ts.direction_valid = ss.direction_valid;
            ts.direction_identity = ss.direction_identity;
            ts.direction_reference_unit_ids = ss.direction_reference_unit_ids;
            ts.pivot_candidate_valid = ss.pivot_candidate_valid;
            ts.pivot_candidate_identity = ss.pivot_candidate_identity;
            ts.pivot_target_composition_identity = ss.pivot_target_composition_identity;
            ts.pivot_source_composition_version = ss.pivot_source_composition_version;
            ts.pivot_reference_unit_ids = ss.pivot_reference_unit_ids;
            ts.unit_copy_progress = ss.unit_copy_progress;
            ts.opportunity_cost_available = ss.opportunity_cost_available;
            ts.strategic_context_sequence = ss.strategic_context_sequence;
            ts.planner_outputs_valid = ss.planner_outputs_valid;
            ts.planner_output_sequence = ss.planner_output_sequence;
            ts.unit_priorities = ss.unit_priorities;
            ts.opportunity_costs = ss.opportunity_costs;
            ts.lineup_selected_unit_ids = ss.lineup_selected_unit_ids;
            ts.lineup_entry_unit_ids = ss.lineup_entry_unit_ids;
            ts.lineup_exit_unit_ids = ss.lineup_exit_unit_ids;
            ts.lineup_deferred_unit_ids = ss.lineup_deferred_unit_ids;
            ts.strategic_refresh_failed = ss.strategic_refresh_failed;
            ts.strategic_refresh_failure_reason = ss.strategic_refresh_failure_reason;
#define COPY_SEMANTIC_FIELD(field) target.field = source.field
            COPY_SEMANTIC_FIELD(hp);
            COPY_SEMANTIC_FIELD(damage_taken);
            COPY_SEMANTIC_FIELD(alive);
            COPY_SEMANTIC_FIELD(wins);
            COPY_SEMANTIC_FIELD(losses);
            COPY_SEMANTIC_FIELD(placement);
            COPY_SEMANTIC_FIELD(opponent_id);
            COPY_SEMANTIC_FIELD(gold);
            COPY_SEMANTIC_FIELD(level);
            COPY_SEMANTIC_FIELD(xp);
            COPY_SEMANTIC_FIELD(win_streak);
            COPY_SEMANTIC_FIELD(loss_streak);
            COPY_SEMANTIC_FIELD(gold_before_interest);
            COPY_SEMANTIC_FIELD(interest_if_resolved_now);
            COPY_SEMANTIC_FIELD(board_quality_score);
            COPY_SEMANTIC_FIELD(board_positional_score);
            COPY_SEMANTIC_FIELD(board_structural_score);
            COPY_SEMANTIC_FIELD(board_exposed_carries);
            COPY_SEMANTIC_FIELD(board_frontline_count);
            COPY_SEMANTIC_FIELD(board_isolated_frontline_count);
            COPY_SEMANTIC_FIELD(board_important_bench_units_unplayed);
            COPY_SEMANTIC_FIELD(board_frontline_lane_count);
            COPY_SEMANTIC_FIELD(board_exposed_main_carries);
            COPY_SEMANTIC_FIELD(board_fragile_frontline_count);
            COPY_SEMANTIC_FIELD(board_missing_frontline_count);
            COPY_SEMANTIC_FIELD(board_missing_backline_count);
            COPY_SEMANTIC_FIELD(board_active_trait_count);
            COPY_SEMANTIC_FIELD(board_strategic_fit_score);
            COPY_SEMANTIC_FIELD(board_unit_quality_score);
            COPY_SEMANTIC_FIELD(board_trait_coherence_score);
            COPY_SEMANTIC_FIELD(board);
            COPY_SEMANTIC_FIELD(bench);
            COPY_SEMANTIC_FIELD(shop);
            COPY_SEMANTIC_FIELD(shop_offer_revisions);
            COPY_SEMANTIC_FIELD(item_components);
            COPY_SEMANTIC_FIELD(item_inventory);
            COPY_SEMANTIC_FIELD(equipped_items);
            COPY_SEMANTIC_FIELD(item_component_catalog);
            COPY_SEMANTIC_FIELD(pending_anvil);
            COPY_SEMANTIC_FIELD(pending_anvil_sequence);
            COPY_SEMANTIC_FIELD(pending_anvil_kind);
            COPY_SEMANTIC_FIELD(pending_anvil_options);
            COPY_SEMANTIC_FIELD(item_component_features);
            COPY_SEMANTIC_FIELD(item_inventory_features);
            COPY_SEMANTIC_FIELD(item_recipe_features);
            COPY_SEMANTIC_FIELD(item_inventory_target_fit);
            COPY_SEMANTIC_FIELD(item_recipe_target_fit);
            COPY_SEMANTIC_FIELD(pending_anvil_option_features);
            COPY_SEMANTIC_FIELD(actions_taken_this_round);
            COPY_SEMANTIC_FIELD(board_move_age);
#undef COPY_SEMANTIC_FIELD
        }
        return output;
    };
    const auto carrier = carrier_for_test(*snapshot);
    std::vector<double> carrier_numeric;
    carrier_numeric.reserve(7960);
    const auto carrier_projection = project_player(
        *carrier, 0, 0, catalog, carrier_numeric);
    assert(carrier_projection.sha256 == projection.sha256);
    assert(carrier_projection.item_catalog_sha256 == projection.item_catalog_sha256);
    assert(carrier_numeric == projection.numeric);
    assert(carrier_projection.champion_ids == projection.champion_ids);
    assert(carrier_projection.trait_ids == projection.trait_ids);
    assert(carrier_projection.occupied == projection.occupied);
    assert(carrier_projection.unit_uuids == projection.unit_uuids);
    assert(carrier_projection.shop_offer_revisions == projection.shop_offer_revisions);
    assert(carrier_projection.identity == projection.identity);
    assert(carrier_projection.item_state_identity == projection.item_state_identity);

    // The adapter must preserve the complete v8 identity/provenance contract,
    // not only the numeric and entity buffers. Exercise empty inputs through
    // both source types so carrier changes cannot hide a mismatch behind a
    // fixture populated only with ordinary values.
    auto empty_semantic = std::make_unique<AuditSnapshot>(*snapshot);
    auto& empty_player = empty_semantic->players[0];
    empty_player.board = {};
    empty_player.bench = {};
    empty_player.shop = {};
    empty_player.strategic_state.active_composition_valid = false;
    empty_player.strategic_state.active_composition_id.clear();
    empty_player.strategic_state.active_composition_version = 0;
    empty_player.strategic_state.composition_target_level_valid = false;
    empty_player.strategic_state.composition_target_level_evidence_current = false;
    empty_player.strategic_state.composition_target_level_composition_id.clear();
    empty_player.strategic_state.composition_target_level = 0;
    empty_player.strategic_state.composition_target_level_previous = 0;
    empty_player.strategic_state.composition_target_level_revision_reason.clear();
    empty_player.strategic_state.composition_target_level_plan_version = 0;
    empty_player.strategic_state.composition_target_level_composition_version = 0;
    empty_player.strategic_state.composition_target_level_selected_round = 0;
    empty_player.strategic_state.composition_target_level_reason.clear();
    empty_player.strategic_state.composition_target_level_provenance.clear();
    empty_player.strategic_state.composition_target_level_evidence = {};
    empty_player.strategic_state.active_unit_ids.clear();
    empty_player.strategic_state.active_core_unit_ids.clear();
    empty_player.strategic_state.direction_valid = false;
    empty_player.strategic_state.direction_identity.clear();
    empty_player.strategic_state.direction_reference_unit_ids.clear();
    empty_player.strategic_state.pivot_candidate_valid = false;
    empty_player.strategic_state.pivot_candidate_identity.clear();
    empty_player.strategic_state.pivot_target_composition_identity.clear();
    empty_player.strategic_state.pivot_source_composition_version = 0;
    empty_player.strategic_state.pivot_reference_unit_ids.clear();
    empty_player.strategic_state.unit_copy_progress.clear();
    empty_player.strategic_state.unit_priorities.clear();
    empty_player.strategic_state.opportunity_costs.clear();
    empty_player.strategic_state.opportunity_cost_available = false;
    empty_player.strategic_state.lineup_selected_unit_ids.clear();
    empty_player.strategic_state.lineup_entry_unit_ids.clear();
    empty_player.strategic_state.lineup_exit_unit_ids.clear();
    empty_player.strategic_state.lineup_deferred_unit_ids.clear();
    empty_player.strategic_state.planner_outputs_valid = false;
    empty_player.strategic_state.planner_output_sequence = 0;
    empty_player.item_components.clear();
    empty_player.item_inventory.clear();
    empty_player.equipped_items.clear();
    empty_player.pending_anvil = false;
    empty_player.pending_anvil_sequence = 0;
    empty_player.pending_anvil_kind = -1;
    empty_player.pending_anvil_options.clear();
    empty_player.item_component_features = {};
    empty_player.item_inventory_features = {};
    empty_player.item_recipe_features = {};
    empty_player.item_inventory_target_fit = {};
    empty_player.item_recipe_target_fit = {};
    empty_player.pending_anvil_option_features = {};
    const auto empty_legacy = project_for_test(*empty_semantic);
    const auto empty_carrier = carrier_for_test(*empty_semantic);
    std::vector<double> empty_carrier_numeric;
    const auto empty_carrier_projection = project_player(
        *empty_carrier, 0, 0, catalog, empty_carrier_numeric);
    assert(empty_carrier_projection.sha256 == empty_legacy.sha256);
    assert(empty_carrier_projection.identity == empty_legacy.identity);
    assert(empty_carrier_projection.item_state_identity == empty_legacy.item_state_identity);
    assert(empty_carrier_numeric == empty_legacy.numeric);
    assert(empty_carrier_projection.champion_ids == empty_legacy.champion_ids);
    assert(empty_carrier_projection.trait_ids == empty_legacy.trait_ids);

    const auto close = [](double actual, double expected) { return std::abs(actual - expected) < 1e-6; };

    assert(projection.numeric.size() == 7960);
    assert(projection.champion_ids[0] == 8);
    assert(projection.occupied[0]);
    assert(projection.unit_uuids[0] == "physical-unit-7");
    assert(projection.trait_ids[0][0] > 0);
    const auto trait_digest = tft::semantic::sha256_hex("Trait_Test");
    const auto expected_trait_id = static_cast<std::uint32_t>(
        std::stoul(trait_digest.substr(0, 8), nullptr, 16)) %
        tft::semantic_v9::kTraitVocab + 1;
    assert(tft::semantic_v9::trait_id("Trait_Test") == expected_trait_id);
    assert(close(projection.numeric[70], 1.0));  // target-level validity
    assert(close(projection.numeric[71], 0.9));  // target level 9 / 10
    assert(close(projection.numeric[78], 1.0));  // active unit
    assert(close(projection.numeric[79], 1.0));  // active core
    assert(close(projection.numeric[80], 1.0));  // direction reference
    assert(close(projection.numeric[81], 1.0));  // pivot reference
    assert(close(projection.numeric[111], 0.8)); // native unit priority
    assert(close(projection.numeric[112], 0.5)); // native priority intent
    assert(close(projection.numeric[113], 1.0)); // selected lineup
    assert(close(projection.numeric[114], 1.0)); // lineup target
    assert(close(projection.numeric[115], 0.5)); // opportunity cost value
    assert(close(projection.numeric[116], 1.0)); // opportunity cost available

    // Every item feature block must land at its canonical v9 carrier offset.
    assert(close(projection.numeric[1962], 0.15));
    assert(close(projection.numeric[1972], 0.25));
    assert(close(projection.numeric[2125], 0.35));
    assert(close(projection.numeric[3825], 0.45));
    assert(close(projection.numeric[4158], 0.55));
    assert(close(projection.numeric[7858], 1.0)); // pending anvil
    assert(close(projection.numeric[7861], 0.65)); // first anvil option

    assert(!projection.item_catalog_sha256.empty());
    const auto original_item_catalog_hash = projection.item_catalog_sha256;
    auto changed_item_catalog = std::make_unique<AuditSnapshot>(*snapshot);
    changed_item_catalog->players[0].item_recipe_features[0][1] = 0.125f;
    const auto changed_catalog_projection = project_for_test(*changed_item_catalog);
    assert(changed_catalog_projection.item_catalog_sha256 != original_item_catalog_hash);

    const auto original_hash = projection.sha256;
    auto stale_target_plan = std::make_unique<AuditSnapshot>(*snapshot);
    stale_target_plan->players[0].strategic_state.composition_target_level_evidence_current = false;
    stale_target_plan->players[0].strategic_state.composition_target_level_evidence.available_mask = 0;
    const auto stale_target_projection = project_for_test(*stale_target_plan);
    assert(close(stale_target_projection.numeric[70], 0.0));
    assert(close(stale_target_projection.numeric[71], 0.0));
    assert(stale_target_projection.sha256 != original_hash);

    auto changed = std::make_unique<AuditSnapshot>(*snapshot);
    changed->players[0].strategic_state.unit_priorities[0].priority = 60;
    const auto changed_projection = project_for_test(*changed);
    assert(close(changed_projection.numeric[111], 0.6));
    assert(changed_projection.sha256 != original_hash);

    auto changed_pivot = std::make_unique<AuditSnapshot>(*snapshot);
    changed_pivot->players[0].strategic_state.pivot_candidate_identity = "pivot:alternative";
    const auto changed_pivot_projection = project_for_test(*changed_pivot);
    assert(changed_pivot_projection.sha256 != original_hash);

    auto changed_direction = std::make_unique<AuditSnapshot>(*snapshot);
    changed_direction->players[0].strategic_state.direction_identity = "direction:alternative";
    const auto changed_direction_projection = project_for_test(*changed_direction);
    assert(changed_direction_projection.sha256 != original_hash);

    auto changed_item = std::make_unique<AuditSnapshot>(*snapshot);
    changed_item->players[0].item_inventory_features[0][0] = 0.75f;
    const auto changed_item_projection = project_for_test(*changed_item);
    assert(close(changed_item_projection.numeric[1972], 0.75));
    assert(changed_item_projection.sha256 != original_hash);

    // Missing/unknown catalog identity is represented as unknown (ID 0), not
    // fabricated from an internal integer that is absent from the loaded catalog.
    auto unknown = std::make_unique<AuditSnapshot>(*snapshot);
    unknown->players[0].board[0].champion_id = "TFT_UnknownChampion";
    unknown->players[0].board[0].champion_internal_id = 999;
    unknown->players[0].strategic_state.active_unit_ids.clear();
    unknown->players[0].strategic_state.active_core_unit_ids.clear();
    unknown->players[0].strategic_state.direction_reference_unit_ids.clear();
    unknown->players[0].strategic_state.pivot_reference_unit_ids.clear();
    unknown->players[0].strategic_state.unit_copy_progress.clear();
    unknown->players[0].strategic_state.unit_priorities.clear();
    unknown->players[0].strategic_state.opportunity_costs.clear();
    unknown->players[0].strategic_state.opportunity_cost_available = false;
    unknown->players[0].strategic_state.lineup_selected_unit_ids.clear();
    unknown->players[0].strategic_state.lineup_entry_unit_ids.clear();
    unknown->players[0].strategic_state.planner_outputs_valid = false;
    unknown->players[0].strategic_state.planner_output_sequence = 0;
    const auto unknown_projection = project_for_test(*unknown);
    assert(unknown_projection.champion_ids[0] == 0);
    assert(close(unknown_projection.numeric[70 + 5], 0.0));

    // Target-profile normalization saturates at one and preserves zero as zero.
    auto boundary = std::make_unique<AuditSnapshot>(*snapshot);
    boundary->players[0].board[0].attack_damage = 500.0;
    boundary->players[0].board[0].attack_speed = 3.0;
    boundary->players[0].board[0].max_health = 3000.0;
    boundary->players[0].board[0].armor = 200.0;
    boundary->players[0].board[0].magic_resist = 200.0;
    const auto boundary_projection = project_for_test(*boundary);
    const auto boundary_carrier = carrier_for_test(*boundary);
    std::vector<double> boundary_carrier_numeric;
    const auto boundary_carrier_projection = project_player(
        *boundary_carrier, 0, 0, catalog, boundary_carrier_numeric);
    assert(boundary_carrier_projection.sha256 == boundary_projection.sha256);
    assert(boundary_carrier_projection.identity == boundary_projection.identity);
    assert(boundary_carrier_projection.item_state_identity == boundary_projection.item_state_identity);
    assert(boundary_carrier_numeric == boundary_projection.numeric);
    assert(boundary_carrier_projection.champion_ids == boundary_projection.champion_ids);
    assert(boundary_carrier_projection.trait_ids == boundary_projection.trait_ids);
    assert(close(boundary_projection.numeric[95], 1.0));
    assert(close(boundary_projection.numeric[96], 1.0));
    assert(close(boundary_projection.numeric[97], 1.0));
    assert(close(boundary_projection.numeric[98], 1.0));
    assert(close(boundary_projection.numeric[99], 1.0));

    const auto rejects = [&](const AuditSnapshot& invalid) {
        try {
            std::vector<double> numeric;
            (void)project_player(invalid, 0, 0, catalog, numeric);
        } catch (const std::runtime_error&) {
            return true;
        }
        return false;
    };

    // Current target-level evidence must match the exact decision round/stage.
    auto wrong_target_stage = std::make_unique<AuditSnapshot>(*snapshot);
    wrong_target_stage->players[0].strategic_state
        .composition_target_level_evidence.stage = snapshot->stage - 1;
    assert(rejects(*wrong_target_stage));

    auto wrong_target_round = std::make_unique<AuditSnapshot>(*snapshot);
    wrong_target_round->players[0].strategic_state
        .composition_target_level_evidence.round = snapshot->round - 1;
    assert(rejects(*wrong_target_round));
    auto invalid_item_feature = std::make_unique<AuditSnapshot>(*snapshot);
    invalid_item_feature->players[0].item_recipe_target_fit[0][0] = 1.01f;
    assert(rejects(*invalid_item_feature));
    auto non_finite_item_feature = std::make_unique<AuditSnapshot>(*snapshot);
    non_finite_item_feature->players[0].item_inventory_features[0][0] =
        std::numeric_limits<float>::quiet_NaN();
    assert(rejects(*non_finite_item_feature));
    auto duplicate_priority = std::make_unique<AuditSnapshot>(*snapshot);
    duplicate_priority->players[0].strategic_state.unit_priorities.push_back(
        duplicate_priority->players[0].strategic_state.unit_priorities.front());
    assert(rejects(*duplicate_priority));
    auto unavailable_planner_with_rows = std::make_unique<AuditSnapshot>(*snapshot);
    unavailable_planner_with_rows->players[0].strategic_state.planner_outputs_valid = false;
    assert(rejects(*unavailable_planner_with_rows));
    auto invalid_anvil = std::make_unique<AuditSnapshot>(*snapshot);
    invalid_anvil->players[0].pending_anvil = false;
    invalid_anvil->players[0].pending_anvil_sequence = 5;
    assert(rejects(*invalid_anvil));

    // The process-wide static caches are shared by concurrent lobby workers.
    // Exercise cold and warm lookups concurrently against immutable catalog data.
    constexpr std::size_t worker_count = 8;
    constexpr std::size_t lookups_per_worker = 128;
    std::vector<std::thread> workers;
    std::vector<std::uint32_t> concurrent_trait_ids(worker_count);
    std::vector<std::string> concurrent_catalog_hashes(worker_count);
    workers.reserve(worker_count);
    for (std::size_t worker = 0; worker < worker_count; ++worker) {
        workers.emplace_back([&, worker] {
            for (std::size_t lookup = 0; lookup < lookups_per_worker; ++lookup) {
                concurrent_trait_ids[worker] =
                    tft::semantic_v9::trait_id("Trait_Concurrent_Test");
                concurrent_catalog_hashes[worker] =
                    tft::semantic_v9::item_catalog_fingerprint(snapshot->players[0]);
            }
        });
    }
    for (auto& worker : workers) worker.join();
    for (std::size_t worker = 0; worker < worker_count; ++worker) {
        assert(concurrent_trait_ids[worker] ==
            tft::semantic_v9::trait_id("Trait_Concurrent_Test"));
        assert(concurrent_catalog_hashes[worker] == original_item_catalog_hash);
    }

    return 0;
}
