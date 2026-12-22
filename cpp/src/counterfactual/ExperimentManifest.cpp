#include "counterfactual/ExperimentManifest.hpp"

#include <unordered_map>
#include <unordered_set>

namespace tft::counterfactual {

std::vector<std::string> ExperimentManifest::validate() const {
    std::vector<std::string> errors;

    if (contract_version != 1) {
        errors.emplace_back("unsupported experiment manifest contract version");
    }
    if (experiment_id.empty()) {
        errors.emplace_back("experiment_id is required");
    }
    if (source_revision.empty()) {
        errors.emplace_back("source_revision is required");
    }
    if (catalog_fingerprint.empty()) {
        errors.emplace_back("catalog_fingerprint is required");
    }
    if (configuration_fingerprint.empty()) {
        errors.emplace_back("configuration_fingerprint is required");
    }
    if (horizon_decisions == 0) {
        errors.emplace_back("horizon_decisions must be positive");
    }
    if (source_snapshot_fingerprints.empty()) {
        errors.emplace_back("at least one source snapshot fingerprint is required");
    }
    for (const auto& fingerprint : source_snapshot_fingerprints) {
        if (fingerprint.empty()) {
            errors.emplace_back("source snapshot fingerprints cannot be empty");
            break;
        }
    }

    std::unordered_set<std::string> snapshot_ids;
    for (const auto& fingerprint : source_snapshot_fingerprints) {
        if (!snapshot_ids.insert(fingerprint).second) {
            errors.emplace_back("source snapshot fingerprints must be unique");
            break;
        }
    }

    std::unordered_map<std::uint64_t, DatasetSplit> episode_splits;
    for (const auto& assignment : episode_assignments) {
        if (assignment.episode_id == 0) {
            errors.emplace_back("episode assignments require non-zero episode ids");
            break;
        }
        const auto [it, inserted] =
            episode_splits.emplace(assignment.episode_id, assignment.split);
        if (!inserted && it->second != assignment.split) {
            errors.emplace_back("an episode cannot belong to multiple dataset splits");
            break;
        }
    }

    if (episode_assignments.empty()) {
        errors.emplace_back("episode assignments are required");
    }

    return errors;
}

} // namespace tft::counterfactual
