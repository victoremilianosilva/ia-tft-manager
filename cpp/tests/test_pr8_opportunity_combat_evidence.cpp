#include "strategy/OpportunityCostProducer.hpp"
#include "combat/CombatEvidence.hpp"
#include "strategy/EconomicController.hpp"

#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <limits>
#include <string>
#include <utility>

using namespace tft;

int main() {
    strategy::OpportunityCostProducer producer;
    const strategy::OpportunitySnapshotIdentity identity{7, 0, 2, 1};
    strategy::OpportunityAlternativeEvidence reroll;
    reroll.identity = identity;
    reroll.candidate_id = "reroll";
    reroll.value_basis = "shared_utility.v1";
    // Gross value must cover direct and interest costs; the producer then
    // computes the net forgone value exactly once (5.0 - 3.0 = 2.0).
    reroll.marginal_strategic_value = 4.2;
    reroll.upgrade_value = 0.8;
    reroll.horizon_rounds = 2;
    reroll.uncertainty = 0.4;
    reroll.available = true;
    reroll.identity_valid = true;
    // Explicit cost components are subtracted once by the producer.
    reroll.direct_economy_cost = 2.0;
    reroll.interest_cost = 1.0;
    auto opportunity = producer.evaluate("buy-xp", {reroll}, 2, "shared_utility.v1", identity);
    assert(opportunity.available);
    assert(std::abs(opportunity.cost - 2.0) < 1e-9);
    assert(opportunity.sacrificed_candidate_id == "reroll");
    assert(opportunity.horizon_rounds == 2);
    assert(std::abs(opportunity.gross_value - 5.0) < 1e-9);
    assert(std::abs(opportunity.direct_economy_cost - 2.0) < 1e-9);
    assert(std::abs(opportunity.interest_cost - 1.0) < 1e-9);
    assert(std::abs(opportunity.net_value - 2.0) < 1e-9);
    assert(std::abs(opportunity.risk_adjusted_value - 1.2) < 1e-9);
    assert(!producer.evaluate("buy-xp", {}, 2, "shared_utility.v1", identity).available);
    assert(!producer.evaluate("buy-xp", {reroll}, 3, "shared_utility.v1", identity).available);
    assert(!producer.evaluate("buy-xp", {reroll}, 2, "different_utility.v1", identity).available);
    auto high_uncertainty = reroll;
    high_uncertainty.candidate_id = "high-uncertainty";
    high_uncertainty.marginal_strategic_value = 5.0;
    high_uncertainty.upgrade_value = 0.0;
    high_uncertainty.uncertainty = 0.95;
    auto lower_uncertainty = reroll;
    lower_uncertainty.candidate_id = "lower-uncertainty";
    // Both alternatives inherit the same 3.0 economy/interest costs.
    // The lower-uncertainty candidate has net value 1.0 and risk-adjusted
    // value 1.0, beating the high-uncertainty candidate's 0.1.
    lower_uncertainty.marginal_strategic_value = 4.0;
    lower_uncertainty.upgrade_value = 0.0;
    lower_uncertainty.uncertainty = 0.0;
    const auto risk_adjusted = producer.evaluate(
        "buy-xp", {high_uncertainty, lower_uncertainty}, 2, "shared_utility.v1", identity);
    assert(risk_adjusted.available);
    assert(risk_adjusted.sacrificed_candidate_id == "lower-uncertainty");
    assert(std::abs(risk_adjusted.cost - 1.0) < 1e-9);

    // Each factual value dimension contributes to the same declared utility
    // basis, while economic costs are subtracted exactly once.
    const auto evaluate_dimension = [&](const std::string& candidate_id,
        double progression, double unit, double upgrade, double liquidity,
        double direct_cost, double interest_cost, double prior_cost) {
        auto candidate = reroll;
        candidate.candidate_id = candidate_id;
        candidate.marginal_strategic_value = 0.0;
        candidate.progression_value = progression;
        candidate.unit_value = unit;
        candidate.upgrade_value = upgrade;
        candidate.liquidity_value = liquidity;
        candidate.direct_economy_cost = direct_cost;
        candidate.interest_cost = interest_cost;
        candidate.prior_opportunity_cost = prior_cost;
        candidate.uncertainty = 0.0;
        return producer.evaluate("buy-xp", {candidate}, 2,
            "shared_utility.v1", identity);
    };
    assert(std::abs(evaluate_dimension("progression", 2.0, 0, 0, 0, 0, 0, 0).cost - 2.0) < 1e-9);
    assert(std::abs(evaluate_dimension("unit", 0, 2.0, 0, 0, 0, 0, 0).cost - 2.0) < 1e-9);
    assert(std::abs(evaluate_dimension("upgrade", 0, 0, 2.0, 0, 0, 0, 0).cost - 2.0) < 1e-9);
    assert(std::abs(evaluate_dimension("flexibility", 0, 0, 0, 2.0, 0, 0, 0).cost - 2.0) < 1e-9);
    assert(std::abs(evaluate_dimension("net-costs", 5.0, 0, 0, 0, 1.0, 1.0, 1.0).cost - 2.0) < 1e-9);

    auto no_confidence = reroll;
    no_confidence.candidate_id = "no-confidence";
    no_confidence.uncertainty = 1.0;
    assert(!producer.evaluate("buy-xp", {no_confidence}, 2, "shared_utility.v1", identity).available);

    reroll.identity_valid = false;
    assert(!producer.evaluate("buy-xp", {reroll}, 2, "shared_utility.v1", identity).available);

    // A candidate from another decision sequence/round is stale even when its
    // producer marks the row as internally valid.
    auto stale_sequence = reroll;
    stale_sequence.identity_valid = true;
    stale_sequence.identity.sequence += 1;
    assert(!producer.evaluate("buy-xp", {stale_sequence}, 2,
        "shared_utility.v1", identity).available);
    auto stale_round = reroll;
    stale_round.identity_valid = true;
    stale_round.identity.round += 1;
    assert(!producer.evaluate("buy-xp", {stale_round}, 2,
        "shared_utility.v1", identity).available);

    // Candidate identity must be unique within one competing-alternative set.
    auto duplicate_candidate = reroll;
    duplicate_candidate.identity_valid = true;
    const auto duplicate_result = producer.evaluate(
        "buy-xp", {duplicate_candidate, duplicate_candidate}, 2,
        "shared_utility.v1", identity);
    assert(!duplicate_result.available);
    assert(duplicate_result.reason == "duplicate_competing_candidate_identity");

    // Non-finite values cannot become an apparently attractive opportunity.
    auto non_finite_value = reroll;
    non_finite_value.identity_valid = true;
    non_finite_value.marginal_strategic_value =
        std::numeric_limits<double>::infinity();
    assert(!producer.evaluate("buy-xp", {non_finite_value}, 2,
        "shared_utility.v1", identity).available);

    // Finite components whose sum overflows must also be rejected.
    auto overflowed_value = reroll;
    overflowed_value.identity_valid = true;
    overflowed_value.marginal_strategic_value =
        std::numeric_limits<double>::max();
    overflowed_value.progression_value =
        std::numeric_limits<double>::max();
    assert(!producer.evaluate("buy-xp", {overflowed_value}, 2,
        "shared_utility.v1", identity).available);

    // Fully consumed or negative net alternatives are neutral.
    auto fully_consumed = reroll;
    fully_consumed.identity_valid = true;
    fully_consumed.marginal_strategic_value = 1.0;
    fully_consumed.upgrade_value = 0.0;
    fully_consumed.direct_economy_cost = 0.5;
    fully_consumed.interest_cost = 0.5;
    assert(!producer.evaluate("buy-xp", {fully_consumed}, 2,
        "shared_utility.v1", identity).available);

    auto negative_direct_cost = reroll;
    negative_direct_cost.identity_valid = true;
    negative_direct_cost.direct_economy_cost = -1.0;
    assert(!producer.evaluate("buy-xp", {negative_direct_cost}, 2,
        "shared_utility.v1", identity).available);
    auto negative_interest_cost = reroll;
    negative_interest_cost.identity_valid = true;
    negative_interest_cost.interest_cost = -1.0;
    assert(!producer.evaluate("buy-xp", {negative_interest_cost}, 2,
        "shared_utility.v1", identity).available);
    auto negative_prior_cost = reroll;
    negative_prior_cost.identity_valid = true;
    negative_prior_cost.prior_opportunity_cost = -1.0;
    assert(!producer.evaluate("buy-xp", {negative_prior_cost}, 2,
        "shared_utility.v1", identity).available);

    combat_evidence::CombatSnapshot snapshot;
    snapshot.match_id = 7; snapshot.player_id = 0; snapshot.opponent_id = 1;
    snapshot.round = 8; snapshot.sequence = 10; snapshot.engine_decision_sequence = 100;
    snapshot.player_hp = 34.5;
    snapshot.opponent_hp = 51; snapshot.player_roster_complete = true;
    snapshot.opponent_roster_complete = true;
    snapshot.player_unit_ids = {"p1", "p2"};
    snapshot.opponent_unit_ids = {"o1"};
    assert(combat_evidence::CombatSnapshotBuilder{}.validate(snapshot).valid);
    assert(!combat_evidence::CombatSnapshotBuilder{}.validate(snapshot, 11).valid);
    auto overlapping_roster = snapshot;
    overlapping_roster.opponent_unit_ids = {"p1"};
    assert(!combat_evidence::CombatSnapshotBuilder{}.validate(overlapping_roster).valid);
    std::int32_t opponent = -1;
    assert(combat_evidence::MatchupResolver{}.resolve(snapshot, 1, opponent));
    assert(opponent == 1);
    assert(!combat_evidence::MatchupResolver{}.resolve(snapshot, 2, opponent));

    combat_evidence::CombatCoverage partial;
    partial.units_seen = 2; partial.units_supported = 1;
    partial.abilities_seen = 2; partial.abilities_supported = 1;
    partial.unsupported_abilities = 1;
    const auto partial_result = combat_evidence::CombatCoverageValidator{}.validate(partial);
    assert(!partial_result.complete);
    assert(partial_result.status == "partial_unsupported_mechanics");

    std::vector<combat_evidence::ObservedCombatOutcome> outcomes;
    for (std::uint64_t i = 1; i <= 40; ++i)
        outcomes.push_back({7, 0, static_cast<std::uint32_t>(i), i,
            static_cast<double>(i), true, "versioned_replay_outcome.v1",
            "replay-artifact-7", "tft-replay-dataset.v1"});
    const auto calibrator = combat_evidence::CombatPredictionCalibrator{};
    combat_evidence::CombatCalibrationCohort cohort;
    cohort.round = 50;
    cohort.horizon_rounds = 1;
    cohort.engine_version = "combat-engine-generic.v1";
    cohort.composition_signature = "composition-sha256";
    cohort.mechanics_signature = "mechanics-sha256";
    std::vector<combat_evidence::ObservedCombatOutcome> cohort_outcomes;
    for (std::uint64_t i = 0; i < 40; ++i) {
        combat_evidence::ObservedCombatOutcome sample;
        sample.match_id = 100 + i;
        sample.player_id = static_cast<std::int32_t>(i % 8);
        sample.round = 50;
        sample.sequence = 5;
        sample.incoming_damage = static_cast<double>(i + 1);
        sample.observed = true;
        sample.source = "versioned_replay_outcome.v1";
        sample.replay_artifact_id = "combat-replay-" + std::to_string(i % 3);
        sample.dataset_version = "combat-dataset.v2";
        sample.engine_version = cohort.engine_version;
        sample.composition_signature = cohort.composition_signature;
        sample.mechanics_signature = cohort.mechanics_signature;
        sample.horizon_rounds = 1;
        cohort_outcomes.push_back(sample);
    }
    auto target_match_leak = cohort_outcomes.front();
    target_match_leak.match_id = 7;
    target_match_leak.incoming_damage = 999.0;
    cohort_outcomes.push_back(target_match_leak);
    const auto cohort_distribution = calibrator.calibrate_for_cohort(
        cohort_outcomes, 7, 0, 50, 50, cohort, 30);
    assert(cohort_distribution.sample_count == 40);
    assert(cohort_distribution.source == "experimental_replay_cohort_distribution.v1");
    assert(cohort_distribution.replay_artifact_ids.size() == 3);
    assert(!cohort_distribution.calibrated);
    auto duplicate_cohort = cohort_outcomes;
    duplicate_cohort.push_back(duplicate_cohort.front());
    const auto invalid_cohort = calibrator.calibrate_for_cohort(
        duplicate_cohort, 7, 0, 50, 50, cohort, 30);
    assert(invalid_cohort.source == "invalid_duplicate_match_cohort_sample");
    auto mixed_dataset = cohort_outcomes;
    mixed_dataset[1].dataset_version = "combat-dataset.v3";
    const auto invalid_dataset = calibrator.calibrate_for_cohort(
        mixed_dataset, 7, 0, 50, 50, cohort, 30);
    assert(invalid_dataset.source == "invalid_mixed_dataset_versions");

    outcomes.push_back({7, 0, 2, 41, 999.0, true, "combat_engine_simulation",
        "synthetic-run", "tft-replay-dataset.v1"}); // simulation is not an observed replay
    outcomes.push_back({7, 0, 1, 50, 999.0, true, "versioned_replay_outcome.v1",
        "replay-artifact-7", "tft-replay-dataset.v1"}); // sequence at/after decision is stale
    auto diagnostic_distribution =
        calibrator.calibrate(outcomes, 7, 0, 50, 50, 30);
    assert(!diagnostic_distribution.calibrated &&
        diagnostic_distribution.sample_count == 40);
    assert(diagnostic_distribution.source ==
        "experimental_same_match_diagnostic_distribution.v1");
    assert(diagnostic_distribution.p50 == 20.0 &&
        diagnostic_distribution.p90 == 36.0);
    auto distribution = cohort_distribution;

    combat_evidence::CalibrationAcceptanceCriteria criteria;
    criteria.approved = true;
    criteria.protocol_id = "combat-calibration.v1";
    criteria.minimum_training_samples = 30;
    criteria.minimum_validation_samples = 20;
    criteria.minimum_test_samples = 30;
    criteria.maximum_mae = 5.0;
    criteria.minimum_p90_coverage = 0.85;
    criteria.maximum_p90_coverage = 0.95;
    criteria.maximum_brier_score = 0.10;
    combat_evidence::CalibrationValidationMetrics metrics;
    metrics.report_sha256 = std::string(64, 'a');
    metrics.training_sample_count = 40;
    metrics.train_manifest_sha256 = std::string(64, 'b');
    metrics.validation_manifest_sha256 = std::string(64, 'c');
    metrics.test_manifest_sha256 = std::string(64, 'd');
    metrics.episode_splits_disjoint = true;
    metrics.validation_sample_count = 25;
    metrics.test_sample_count = 40;
    metrics.mae = 1.2;
    metrics.p90_coverage = 0.90;
    metrics.brier_score = 0.05;
    assert(!combat_evidence::approve_calibration(
        diagnostic_distribution, metrics, criteria));
    auto malformed_distribution = cohort_distribution;
    malformed_distribution.observed_damage_samples.pop_back();
    assert(!combat_evidence::approve_calibration(
        malformed_distribution, metrics, criteria));
    assert(combat_evidence::approve_calibration(distribution, metrics, criteria));
    assert(distribution.calibrated);
    auto tampered_distribution = distribution;
    tampered_distribution.observed_damage_samples.front() = 999.0;
    assert(!combat_evidence::derive_survival_risk(
        34.5, tampered_distribution).available);
    auto unapproved_distribution = cohort_distribution;
    assert(!combat_evidence::derive_survival_risk(34.5, unapproved_distribution).available);
    auto unapproved_criteria = criteria;
    unapproved_criteria.approved = false;
    assert(!combat_evidence::approve_calibration(
        unapproved_distribution, metrics, unapproved_criteria));
    auto overlapping_splits = metrics;
    overlapping_splits.test_manifest_sha256 = overlapping_splits.train_manifest_sha256;
    assert(!combat_evidence::approve_calibration(
        unapproved_distribution, overlapping_splits, criteria));
    auto risk = combat_evidence::derive_survival_risk(34.5, distribution);
    assert(risk.available && std::abs(risk.elimination_risk - 0.15) < 1e-9);
    const auto integer_hp_risk = combat_evidence::derive_survival_risk(34.0, distribution);
    assert(integer_hp_risk.available &&
        std::abs(integer_hp_risk.elimination_risk - 0.175) < 1e-9);
    strategy::StrategicSharedContext context;
    context.match_id = 7;
    context.player_id = 0;
    context.round = 50;
    context.sequence = 50;
    assert(combat_evidence::apply_to_economic_context(risk, context));
    assert(context.combat_calibration_protocol_id == "combat-calibration.v1");
    assert(context.combat_calibration_report_sha256 == std::string(64, 'a'));
    assert(context.combat_dataset_version == "combat-dataset.v2");
    assert(context.combat_replay_artifact_ids.size() == 3);
    auto horizon_criteria = criteria;
    horizon_criteria.protocol_id = "combat-horizon.v1";
    auto horizon_metrics = metrics;
    horizon_metrics.report_sha256 = std::string(64, 'e');
    std::vector<combat_evidence::CombatHorizonTrajectory> trajectories;
    for (std::uint64_t i = 0; i < 40; ++i) {
        combat_evidence::CombatHorizonTrajectory trajectory;
        trajectory.scenario_id = "scenario-" + std::to_string(i);
        trajectory.match_id = 7;
        trajectory.player_id = 0;
        trajectory.scenario_weight = 1.0 / 40.0;
        trajectory.uncertainty = 0.10;
        trajectory.engine_version = "combat-engine.v1";
        trajectory.composition_signature = "composition-sha256";
        trajectory.mechanics_signature = "mechanics-sha256";
        trajectory.replay_artifact_id = "trajectory-replay-" + std::to_string(i % 4);
        trajectory.dataset_version = "combat-trajectories.v1";
        trajectory.source = "experimental_replay_trajectory.v1";
        trajectory.steps.push_back({50, 50, 1, 5.0, 0.0});
        trajectory.steps.push_back({51, 51, 2, i < 20 ? 16.0 : 5.0, 0.0});
        assert(combat_evidence::approve_trajectory_calibration(
            trajectory, horizon_metrics, horizon_criteria));
        trajectories.push_back(std::move(trajectory));
    }
    const auto multi_round_risk = combat_evidence::derive_multi_round_survival_risk(
        20.0, 7, 0, 50, 50, 2, trajectories, 30);
    assert(multi_round_risk.available);
    assert(multi_round_risk.horizon_rounds == 2);
    assert(std::abs(multi_round_risk.expected_damage - 15.5) < 1e-9);
    assert(std::abs(multi_round_risk.elimination_risk - 0.5) < 1e-9);
    assert(multi_round_risk.uncertainty > 0.0 &&
        multi_round_risk.uncertainty <= 1.0);
    auto incomplete_trajectories = trajectories;
    incomplete_trajectories.front().steps.pop_back();
    assert(!combat_evidence::derive_multi_round_survival_risk(
        20.0, 7, 0, 50, 50, 2, incomplete_trajectories, 30).available);
    auto duplicate_trajectories = trajectories;
    duplicate_trajectories.back().scenario_id =
        duplicate_trajectories.front().scenario_id;
    assert(!combat_evidence::derive_multi_round_survival_risk(
        20.0, 7, 0, 50, 50, 2, duplicate_trajectories, 30).available);
    auto invalid_weight_trajectories = trajectories;
    invalid_weight_trajectories.front().scenario_weight = 0.0;
    assert(!combat_evidence::derive_multi_round_survival_risk(
        20.0, 7, 0, 50, 50, 2, invalid_weight_trajectories, 30).available);

    strategy::StrategicSharedContext multi_context;
    multi_context.match_id = 7;
    multi_context.player_id = 0;
    multi_context.round = 50;
    multi_context.sequence = 50;
    assert(combat_evidence::apply_to_economic_context(multi_round_risk, multi_context));
    assert(multi_context.combat_evidence_horizon_rounds == 2);
    assert(multi_context.combat_calibration_protocol_id == "combat-horizon.v1");
    assert(multi_context.combat_calibration_report_sha256 == std::string(64, 'e'));
    assert(multi_context.combat_dataset_version == "combat-trajectories.v1");
    assert(multi_context.combat_replay_artifact_ids.size() == 4);
    multi_context.alive = true;
    multi_context.hp = 20.0;
    multi_context.gold = 35;
    multi_context.level = 7;
    multi_context.xp_to_next = 10;
    multi_context.win_streak = 1;
    multi_context.evidence.hp = true;
    multi_context.evidence.gold = true;
    multi_context.evidence.level = true;
    multi_context.evidence.xp_to_next = true;
    multi_context.evidence.streaks = true;
    const auto multi_economic = strategy::EconomicController{}.evaluate(multi_context);
    assert(multi_economic.evidence_invalid.empty());
    assert(multi_economic.sufficient_evidence);

    auto stale_context = context;
    stale_context.sequence = 49;
    assert(!combat_evidence::apply_to_economic_context(risk, stale_context));
    assert(context.evidence.estimated_incoming_damage);
    assert(context.evidence.elimination_risk);
    context.alive = true;
    context.hp = 34.5;
    context.gold = 35;
    context.level = 7;
    context.xp_to_next = 10;
    context.win_streak = 1;
    context.evidence.hp = true;
    context.evidence.gold = true;
    context.evidence.level = true;
    context.evidence.xp_to_next = true;
    context.evidence.streaks = true;
    const auto economic = strategy::EconomicController{}.evaluate(context);
    assert(economic.evidence_invalid.empty());
    assert(economic.sufficient_evidence);
    assert(std::find(economic.evidence_used.begin(), economic.evidence_used.end(),
        "estimated_incoming_damage") != economic.evidence_used.end());
    assert(std::find(economic.evidence_used.begin(), economic.evidence_used.end(),
        "elimination_risk") != economic.evidence_used.end());
    assert(economic.survival_pressure > 0.0);
    auto stale_combat_context = context;
    stale_combat_context.combat_evidence_sequence = 49;
    const auto stale_economic =
        strategy::EconomicController{}.evaluate(stale_combat_context);
    assert(std::find(stale_economic.evidence_invalid.begin(),
        stale_economic.evidence_invalid.end(),
        "combat_evidence_provenance_horizon_or_sequence") !=
        stale_economic.evidence_invalid.end());
    assert(!combat_evidence::derive_survival_risk(34, {}).available);
    outcomes.push_back(outcomes.front());
    const auto duplicate = calibrator.calibrate(outcomes, 7, 0, 50, 50, 30);
    assert(!duplicate.calibrated);
    assert(duplicate.source == "invalid_duplicate_outcome_sequence");
    std::cout << "PR8 opportunity and combat evidence tests passed\n";
}
