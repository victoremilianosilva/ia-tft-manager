#include "counterfactual/CounterfactualReplayRunner.hpp"
#include "lobby/TftEngine.hpp"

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

        if (episodes_per_split < 2 || episodes_per_split > 100) {
            throw std::invalid_argument("episodes_per_split must be in [2, 100].");
        }
        if (horizon == 0 || horizon > 64) {
            throw std::invalid_argument("horizon must be in [1, 64].");
        }
        if (source_revision.empty()) throw std::invalid_argument("source_revision is required.");

        fs::create_directories(output_dir);
        const auto champion_fingerprint = hash_file(champion_catalog);
        const auto item_fingerprint = hash_file(item_catalog);
        const std::string config_identity =
            "player=0;observed_policy=legal_pass_or_forced_anvil;"
            "continuation=fixed_all_pass;horizon=" + std::to_string(horizon) +
            ";branches=native_opportunity_enumerator;runner_contract=1";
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
            {"contract_id", "tft.counterfactual-experiment-dataset.v1"},
            {"contract_version", 1},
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
            {"continuation_policy", "fixed_all_pass"},
            {"reward_activation_allowed", false},
            {"episode_assignments", json::array()}
        };

        for (std::size_t split_index = 0; split_index < split_names.size(); ++split_index) {
            const auto& split = split_names[split_index];
            json reports = json::array();

            for (std::uint32_t episode_index = 0;
                 episode_index < episodes_per_split; ++episode_index) {
                const auto seed = base_seed + split_offsets[split_index] + episode_index;
                (void)engine.reset(seed, true);

                const auto checkpoint = engine.capture_counterfactual_snapshot();
                if (!checkpoint) throw std::runtime_error("Native Engine returned an empty checkpoint.");
                auto source = std::make_unique<tft::AuditSnapshot>(engine.get_audit_snapshot());
                const auto observed_actions = observed_pass_actions(engine);

                auto report = runner.run_from_native_decision(
                    engine, checkpoint, *source, 0, observed_actions, horizon);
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
                    {"source_audit_fingerprint", report.source_audit_fingerprint}
                });
                reports.push_back(report.to_json());
                std::cout << "completed split=" << split
                          << " episode=" << report.episode_id
                          << " seed=" << seed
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
