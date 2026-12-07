#include "counterfactual/ExperimentManifest.hpp"

#include <cassert>

int main() {
    using tft::counterfactual::DatasetSplit;
    using tft::counterfactual::EpisodeAssignment;
    using tft::counterfactual::ExperimentManifest;

    ExperimentManifest manifest;
    manifest.experiment_id = "opportunity-cost-validation";
    manifest.source_revision = "abc123";
    manifest.catalog_fingerprint = "catalog-sha256";
    manifest.configuration_fingerprint = "config-sha256";
    manifest.seed = 42;
    manifest.horizon_decisions = 12;
    manifest.source_snapshot_fingerprints = {"snapshot-a", "snapshot-b"};
    manifest.episode_assignments = {
        {101, DatasetSplit::Train},
        {102, DatasetSplit::Validation},
        {103, DatasetSplit::Test}
    };

    assert(manifest.validate().empty());

    auto overlapping = manifest;
    overlapping.episode_assignments.push_back({101, DatasetSplit::Test});
    assert(!overlapping.validate().empty());

    auto duplicate_snapshot = manifest;
    duplicate_snapshot.source_snapshot_fingerprints.push_back("snapshot-a");
    assert(!duplicate_snapshot.validate().empty());

    auto incomplete = manifest;
    incomplete.configuration_fingerprint.clear();
    incomplete.horizon_decisions = 0;
    assert(!incomplete.validate().empty());

    return 0;
}
