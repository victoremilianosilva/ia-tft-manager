#include "counterfactual/CounterfactualReplayRunner.hpp"
#include "lobby/NativeOpportunityContext.hpp"
#include "lobby/TftEngine.hpp"
#include "strategy/NativeOpportunityEnumerator.hpp"

#include <nlohmann/json.hpp>

#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <iterator>
#include <memory>
#include <stdexcept>
#include <limits>
#include <string>
#include <vector>

namespace fs = std::filesystem;
using json = nlohmann::json;

namespace {

std::uint64_t fnv1a(const std::string& value) {
    std::uint64_t hash = 14695981039346656037ULL;
    for (const unsigned char byte : value) {
        hash ^= byte;
        hash *= 1099511628211ULL;
    }
    return hash;
}

std::string hash_file(const fs::path& path) {
    std::ifstream input(path, std::ios::binary);
    if (!input) throw std::runtime_error("Cannot open fingerprint input: " + path.string());
    std::string bytes((std::istreambuf_iterator<char>(input)), std::istreambuf_iterator<char>());
    return std::to_string(fnv1a(bytes));
}

std::array<tft::PlayerAction, tft::kPlayersPerLobby> observed_pass_actions(
    tft::TFTEngine& engine
) {
    std::array<tft::PlayerAction, tft::kPlayersPerLobby> actions{};
    const auto masks = engine.get_action_masks();
    for (std::size_t player = 0; player < actions.size(); ++player) {
        const auto& mask = masks[player];
        const auto enabled_types = std::count(mask.type_mask.begin(), mask.type_mask.end(), 1);
        if (mask.type_mask[6] == 0 && mask.type_mask[7] == 1 &&
            enabled_types == 1 && mask.item_target_mask[0] == 1) {
            const auto option = std::find(mask.item_inventory_mask.begin(),
                mask.item_inventory_mask.end(), 1);
            if (option == mask.item_inventory_mask.end()) {
                throw std::runtime_error("Forced anvil has no legal inventory option.");
            }
            const auto index = static_cast<std::int32_t>(
                std::distance(mask.item_inventory_mask.begin(), option));
            actions[player].values = {7, index, 0, 0, 0, 0};
        } else if (mask.type_mask[6] != 1) {
            throw std::runtime_error("PASS is not legal and no supported forced-anvil action applies.");
        }
    }
    return actions;
}

std::uint64_t mix_seed(std::uint64_t value) {
    value += 0x9e3779b97f4a7c15ULL;
    value = (value ^ (value >> 30U)) * 0xbf58476d1ce4e5b9ULL;
    value = (value ^ (value >> 27U)) * 0x94d049bb133111ebULL;
    return value ^ (value >> 31U);
}

std::shared_ptr<tft::NativeDecisionState> capture_decision_owner(
    tft::TFTEngine& engine
) {
    auto owner = std::make_shared<tft::NativeDecisionState>();
    owner->semantic_projection = engine.get_semantic_projection();
    owner->action_masks = engine.get_action_masks();
    // The opportunity enumerator consumes only the compact semantic projection
    // and masks; do not allocate a full audit snapshot during warmup.
    return owner;
}

std::array<tft::PlayerAction, tft::kPlayersPerLobby> behavior_policy_actions(
    tft::TFTEngine& engine,
    std::uint64_t seed,
    std::uint64_t decision_index,
    bool force_pass = false
) {
    auto actions = observed_pass_actions(engine);
    if (force_pass) return actions;

    const auto owner = capture_decision_owner(engine);
    const tft::strategy::NativeOpportunityEnumerator enumerator;
    const auto masks = engine.get_action_masks();
    for (std::size_t player = 0; player < actions.size(); ++player) {
        const auto& mask = masks[player];
        const auto enabled_types = std::count(mask.type_mask.begin(), mask.type_mask.end(), 1);
        const bool forced_anvil = mask.type_mask[6] == 0 && mask.type_mask[7] == 1 &&
            enabled_types == 1 && mask.item_target_mask[0] == 1;
        if (forced_anvil) continue; // observed_pass_actions already selected the legal anvil option.

        const tft::NativeOpportunityContext context(owner, player);
        const auto opportunities = enumerator.enumerate(context);
        if (opportunities.empty()) continue;

        // A reproducible exploratory behavior policy, deliberately distinct
        // from PPO. It selects only concrete tuples proven legal by this exact
        // native decision snapshot and otherwise emits PASS.
        const auto random_value = mix_seed(seed ^
            (decision_index * 0x9e3779b97f4a7c15ULL) ^
            (static_cast<std::uint64_t>(player) * 0xbf58476d1ce4e5b9ULL));
        if (random_value % 100U < 72U) {
            actions[player] = opportunities[
                static_cast<std::size_t>((random_value >> 8U) % opportunities.size())].action;
        }
    }
    return actions;
}

std::size_t select_player_with_opportunities(tft::TFTEngine& engine, std::uint64_t seed) {
    const auto owner = capture_decision_owner(engine);
    const tft::strategy::NativeOpportunityEnumerator enumerator;
    std::size_t selected_player = 0;
    std::size_t maximum = 0;
    for (std::size_t player = 0; player < tft::kPlayersPerLobby; ++player) {
        const auto opportunities = enumerator.enumerate(
            tft::NativeOpportunityContext(owner, player));
        const auto count = opportunities.size();
        if (count > maximum ||
            (count == maximum && count > 0 &&
             (mix_seed(seed + player) % 2U == 0U))) {
            maximum = count;
            selected_player = player;
        }
    }
    if (maximum < 2) {
        throw std::runtime_error(
            "Warmup produced no player with at least two concrete native alternatives.");
    }
    return selected_player;
}

void advance_to_sample_round(
    tft::TFTEngine& engine,
    std::uint64_t seed,
    std::uint32_t target_round,
    std::uint64_t& decision_index
) {
    while (!engine.is_done() && engine.round() < target_round) {
        const auto round_before = engine.round();
        // Simulate a bounded preparation window using the Engine's explicit
        // timer contract. PASS does not count as an applied training action,
        // so relying on ten PASS batches would never finish the round. Nine
        // legal exploratory joint actions are followed by one timer-expiry
        // batch; pending anvils still receive their required native choice.
        for (std::uint32_t slot = 0; slot < 10 && engine.round() == round_before &&
             !engine.is_done(); ++slot) {
            const bool expire_timer = slot == 9;
            const auto actions = expire_timer
                ? behavior_policy_actions(engine, seed, decision_index, true)
                : behavior_policy_actions(engine, seed, decision_index, false);
            const auto transition = engine.step(actions, true, expire_timer, false);
            ++decision_index;
            if (transition.lobby_done) break;
        }
        if (engine.round() == round_before && !engine.is_done()) {
            throw std::runtime_error(
                "Native warmup could not advance the lobby to the requested sample round.");
        }
    }
    if (engine.is_done()) {
        throw std::runtime_error("Lobby ended before the requested counterfactual sample boundary.");
    }
}

void write_json(const fs::path& path, const json& value) {
    std::ofstream output(path, std::ios::binary | std::ios::trunc);
    if (!output) throw std::runtime_error("Cannot write experiment output: " + path.string());
    output << value.dump(2) << '\n';
    if (!output) throw std::runtime_error("Failed while writing experiment output: " + path.string());
}

} // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 8) {
            std::cerr << "Usage: counterfactual_experiment_runner <champion_catalog> <item_catalog> "
                         "<output_dir> <base_seed> <episodes_per_split>=2 <horizon> <source_revision>\n";
            return 2;
        }

        const fs::path champion_catalog = argv[1];
        const fs::path item_catalog = argv[2];
        const fs::path output_dir = argv[3];
        const std::uint64_t base_seed = std::stoull(argv[4]);
        const std::uint32_t episodes_per_split = static_cast<std::uint32_t>(std::stoul(argv[5]));
        const std::uint32_t horizon = static_cast<std::uint32_t>(std::stoul(argv[6]));
        const std::string source_revision = argv[7];

        if (episodes_per_split < 6 || episodes_per_split > 100) {
            throw std::invalid_argument("episodes_per_split must be in [6, 100] to cover every sampled round in each split.");
        }
        if (horizon == 0 || horizon > 64) {
            throw std::invalid_argument("horizon must be in [1, 64].");
        }
        if (source_revision.empty()) throw std::invalid_argument("source_revision is required.");

        fs::create_directories(output_dir);
        const auto champion_fingerprint = hash_file(champion_catalog);
        const auto item_fingerprint = hash_file(item_catalog);
        const std::string config_identity =
            "player=selected_max_legal_alternatives;"
            "sampling=stratified_rounds_3_to_8_per_split;"
            "observed_policy=seeded_native_legal_behavior_v1;"
            "warmup=nine_exploratory_decisions_then_timer_expiry;"
            "continuation=fixed_pass_forced_anvil;horizon=" + std::to_string(horizon) +
            ";branches=native_opportunity_enumerator;runner_contract=2";
        const auto configuration_fingerprint = std::to_string(fnv1a(config_identity));

        // One Engine instance spans all splits so episode_id remains globally
        // unique. Each reset receives an explicit, disjoint deterministic seed.
        tft::TFTEngine engine(base_seed, champion_catalog.string(), item_catalog.string());
        tft::counterfactual::CounterfactualReplayRunner runner;

        const std::array<std::string, 3> split_names{"train", "validation", "test"};
        const std::array<std::uint64_t, 3> split_offsets{
            0ULL, 1000000ULL, 2000000ULL
        };
        json manifest{
            {"contract_id", "tft.counterfactual-experiment-dataset.v2"},
            {"contract_version", 3},
            {"source_revision", source_revision},
            {"champion_catalog_path", champion_catalog.filename().string()},
            {"champion_catalog_fingerprint", champion_fingerprint},
            {"item_catalog_path", item_catalog.filename().string()},
            {"item_catalog_fingerprint", item_fingerprint},
            {"configuration_identity", config_identity},
            {"configuration_fingerprint", configuration_fingerprint},
            {"base_seed", base_seed},
            {"episodes_per_split", episodes_per_split},
            {"horizon_decisions", horizon},
            {"continuation_policy", "fixed_pass_forced_anvil"},
            {"observed_policy", "seeded_native_legal_behavior_v1"},
            {"warmup_policy", "nine_exploratory_decisions_then_timer_expiry"},
            {"sampling_design", {
                {"kind", "stratified_target_round"},
                {"target_round_min", 3},
                {"target_round_max", 8},
                {"episodes_per_split_minimum", 6},
                {"round_assignment", "round=3+((episode_index+split_index*episodes_per_split)%6)"},
                {"policy_scope", "seeded_native_legal_behavior_not_ppo"}
            }},
            {"reward_activation_allowed", false},
            {"episode_assignments", json::array()}
        };

        for (std::size_t split_index = 0; split_index < split_names.size(); ++split_index) {
            const auto& split = split_names[split_index];
            json reports = json::array();

            for (std::uint32_t episode_index = 0;
                 episode_index < episodes_per_split; ++episode_index) {
                const auto seed = base_seed + split_offsets[split_index] + episode_index;
                (void)engine.reset(seed, false);
                std::uint64_t decision_index = 0;
                const auto target_round = static_cast<std::uint32_t>(
                    2U + ((episode_index + split_index * episodes_per_split) % 6U));
                advance_to_sample_round(engine, seed, target_round, decision_index);

                const auto sampled_player = select_player_with_opportunities(engine, seed);

                // Publish every read-derived source object before checkpointing.
                // get_audit_snapshot() advances its generation and decision
                // projection/mask reads may refresh cached native masks. The
                // checkpoint must own that exact published source boundary.
                auto source = std::make_unique<tft::AuditSnapshot>(engine.get_audit_snapshot());
                const auto observed_actions = behavior_policy_actions(
                    engine, seed, decision_index, false);
                const auto checkpoint = engine.capture_counterfactual_snapshot();
                if (!checkpoint) throw std::runtime_error("Native Engine returned an empty checkpoint.");

                auto report = runner.run_from_native_decision(
                    engine, checkpoint, *source, static_cast<std::int32_t>(sampled_player),
                    observed_actions, horizon);
                if (!report.complete || report.branches.size() < 2 ||
                    report.evidence_deltas.empty()) {
                    throw std::runtime_error(
                        "Native replay did not produce a complete observed/alternative comparison "
                        "for split " + split + ", seed " + std::to_string(seed) +
                        ", episode " + std::to_string(report.episode_id));
                }

                manifest["episode_assignments"].push_back({
                    {"split", split},
                    {"episode_id", report.episode_id},
                    {"seed", seed},
                    {"engine_instance_id", report.engine_instance_id},
                    {"source_snapshot_sequence", report.source_snapshot_sequence},
                    {"source_player_decision_sequence", report.source_player_decision_sequence},
                    {"source_audit_fingerprint", report.source_audit_fingerprint},
                    {"sampled_player_id", sampled_player},
                    {"warmup_target_round", target_round + 1U},
                    {"actual_source_round", report.source_round},
                    {"actual_source_stage", report.source_stage},
                    {"warmup_decisions", decision_index}
                });
                reports.push_back(report.to_json());
                std::cout << "completed split=" << split
                          << " episode=" << report.episode_id
                          << " seed=" << seed
                          << " sample_round=" << (target_round + 1U)
                          << " player=" << sampled_player
                          << " round=" << report.source_round
                          << " stage=" << report.source_stage
                          << " branches=" << report.branches.size()
                          << " horizon=" << horizon << '\n';
            }

            write_json(output_dir / (split + ".json"), reports);
        }

        write_json(output_dir / "manifest.json", manifest);
        std::cout << "Native counterfactual dataset written to "
                  << output_dir.string() << '\n';
        return 0;
    } catch (const std::exception& error) {
        std::cerr << "counterfactual experiment failed: " << error.what() << '\n';
        return 1;
    }
}
