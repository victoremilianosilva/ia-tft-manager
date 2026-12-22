#pragma once

#include <cstdint>
#include <string>
#include <vector>

namespace tft::counterfactual {

// Dataset partition is assigned by episode identity, never by individual rows.
enum class DatasetSplit {
    Train,
    Validation,
    Test
};

struct EpisodeAssignment {
    std::uint64_t episode_id{0};
    DatasetSplit split{DatasetSplit::Train};
};

// Immutable description of one offline counterfactual experiment.
// This contract contains metadata only; it is not an Engine snapshot and
// cannot be used to restore or execute a match.
struct ExperimentManifest {
    std::uint32_t contract_version{1};
    std::string experiment_id;
    std::string source_revision;
    std::string catalog_fingerprint;
    std::string configuration_fingerprint;
    std::uint64_t seed{0};
    std::uint32_t horizon_decisions{0};
    std::vector<std::string> source_snapshot_fingerprints;
    std::vector<EpisodeAssignment> episode_assignments;

    // Returns all contract violations. An empty result means the manifest is
    // structurally valid; it does not approve reward coefficients or results.
    std::vector<std::string> validate() const;
};

} // namespace tft::counterfactual
