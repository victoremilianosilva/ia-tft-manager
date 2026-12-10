#pragma once

#include "strategy/StrategicDirectionPivotAuditRecorder.hpp"

#include <optional>
#include <string>
#include <utility>
#include <vector>

namespace tft::strategy {

// Session-scoped native strategic runtime. It owns canonical strategic publication;
// Audit recording is observational only; failure never changes canonical state.
class UnifiedStrategicRuntime {
public:
    struct Snapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        UnifiedStrategicStateMachine::Snapshot machine;
        StrategicDirectionPivotAuditRecorder::Snapshot recorder;
        std::int32_t last_player_id{-1};
        std::string last_input_fingerprint;
        std::optional<StrategicCycleResult> last_result;
    };

    [[nodiscard]] Snapshot capture_snapshot() const {
        return Snapshot{Snapshot::kVersion, machine_.capture_snapshot(),
            recorder_.capture_snapshot(), last_player_id_,
            last_input_fingerprint_, last_result_};
    }

    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const {
        return snapshot.version == Snapshot::kVersion &&
            machine_.validate_snapshot(snapshot.machine) &&
            StrategicDirectionPivotAuditRecorder::validate_snapshot(snapshot.recorder) &&
            (snapshot.last_player_id >= -1) &&
            (snapshot.last_result.has_value() == !snapshot.last_input_fingerprint.empty());
    }

    bool restore_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;
        if (!recorder_.restore_snapshot(snapshot.recorder) ||
            !machine_.restore_snapshot(snapshot.machine)) return false;
        last_player_id_ = snapshot.last_player_id;
        last_input_fingerprint_ = snapshot.last_input_fingerprint;
        last_result_ = snapshot.last_result;
        return true;
    }

    explicit UnifiedStrategicRuntime(
        composition_intelligence::ActiveCompositionManager& active_composition,
        StrategicCommitment& commitment,
        std::filesystem::path audit_path,
        PivotConfirmationPolicy policy = {})
        : machine_(active_composition, commitment, policy), recorder_(std::move(audit_path)) {}

    StrategicCycleResult refresh(const StrategicCycleAuditContext& context,
                                 const StrategicCycleInput& input) noexcept {
        try {
            const auto fingerprint = input_fingerprint(context, input);
            if (last_result_ && last_player_id_ == context.player_id &&
                last_input_fingerprint_ == fingerprint) {
                // Do not advance pivot hysteresis for an unchanged observation.
                return *last_result_;
            }

            auto result = machine_.refresh(input);
            last_player_id_ = context.player_id;
            last_input_fingerprint_ = fingerprint;
            last_result_ = result;
            (void)recorder_.append(context, input, result);
            return result;
        } catch (...) {
            // The native strategic cycle is isolated from the caller as well.
            StrategicCycleResult result;
            result.phase = StrategicCyclePhase::NoEvidence;
            result.diagnostics.transition_reason = "native_strategic_cycle_exception_contained";
            return result;
        }
    }

    void reset_machine() noexcept {
        // Reset only discovery/pivot orchestration. The canonical active
        // composition is owned and reset by Composition Intelligence.
        machine_.reset();
        last_player_id_ = -1;
        last_input_fingerprint_.clear();
        last_result_.reset();
    }

    void reset_session() noexcept {
        recorder_.reset_session();
        reset_machine();
    }

    const UnifiedStrategicStateMachine& machine() const noexcept { return machine_; }

    std::vector<std::string> get_audit_records() const {
        return recorder_.get_records();
    }

    void clear_audit_records() {
        recorder_.clear_records();
    }

    std::vector<std::string> drain_audit_records() {
        return recorder_.drain_records();
    }

private:
    static nlohmann::json composition_fingerprint(
        const composition_intelligence::CompositionCandidate& candidate
    ) {
        nlohmann::json units = nlohmann::json::array();
        for (const auto& unit : candidate.units) {
            units.push_back({
                {"champion_id", unit.champion_id},
                {"core", unit.core},
                {"priority", unit.priority}
            });
        }
        return {
            {"composition_id", candidate.composition_id},
            {"source", static_cast<std::int32_t>(candidate.source)},
            {"set_id", candidate.set_id},
            {"patch", candidate.patch},
            {"units", std::move(units)},
            {"main_carry_id", candidate.main_carry_id},
            {"target_board_size", candidate.target_board_size},
            {"source_score", candidate.source_score},
            {"source_reference", candidate.source_reference}
        };
    }

    static std::string input_fingerprint(
        const StrategicCycleAuditContext& context,
        const StrategicCycleInput& input
    ) {
        nlohmann::json value = {
            {"match_id", context.match_id},
            {"player_id", context.player_id},
            {"round", context.round},
            {"exploration", {
                {"round", input.exploration.round},
                {"gold_available", input.exploration.gold_available},
                {"composition_defined", input.exploration.composition_defined},
                {"active_composition_identity", input.exploration.active_composition_identity},
                {"selected_initial_direction", input.selected_initial_direction},
                {"previous_direction", input.exploration.previous_direction},
                {"maximum_hypotheses", input.exploration.maximum_hypotheses}
            }}
        };

        auto& exploration = value["exploration"];
        exploration["units"] = nlohmann::json::array();
        for (const auto& unit : input.exploration.units) {
            exploration["units"].push_back({
                {"champion_id", unit.champion_id},
                {"cost", unit.cost},
                {"copies_owned", unit.copies_owned},
                {"star", unit.star},
                {"pool_remaining", unit.pool_remaining},
                {"on_board", unit.on_board},
                {"on_bench", unit.on_bench},
                {"in_shop", unit.in_shop},
                {"carry_potential", unit.carry_potential},
                {"core_potential", unit.core_potential},
                {"board_contribution", unit.board_contribution},
                {"traits", unit.traits}
            });
        }
        exploration["trait_thresholds"] = nlohmann::json::array();
        for (const auto& trait : input.exploration.trait_thresholds) {
            exploration["trait_thresholds"].push_back({
                {"trait", trait.trait},
                {"activation_threshold", trait.activation_threshold}
            });
        }

        value["active_composition"] = input.active_composition
            ? composition_fingerprint(input.active_composition->candidate)
            : nlohmann::json(nullptr);
        if (input.active_composition)
            value["active_composition_version"] = input.active_composition->version;

        value["initial_composition_candidates"] = nlohmann::json::array();
        for (const auto& candidate : input.initial_composition_candidates)
            value["initial_composition_candidates"].push_back(
                composition_fingerprint(candidate));

        if (input.pivot_candidate) {
            value["pivot_candidate"] = {
                {"identity", input.pivot_candidate->identity},
                {"target_direction", input.pivot_candidate->target_direction},
                {"target_composition_identity", input.pivot_candidate->target_composition_identity},
                {"source_direction_anchor_identity", input.pivot_candidate->source_direction_anchor_identity},
                {"source_composition_version", input.pivot_candidate->source_composition_version},
                {"reference_unit_ids", input.pivot_candidate->reference_unit_ids},
                {"evidence", nlohmann::json::array()},
                {"confidence", input.pivot_candidate->confidence},
                {"reason", input.pivot_candidate->reason},
                {"lifecycle", static_cast<std::int32_t>(input.pivot_candidate->lifecycle)}
            };
            for (const auto evidence : input.pivot_candidate->evidence)
                value["pivot_candidate"]["evidence"].push_back(
                    static_cast<std::int32_t>(evidence));
        } else {
            value["pivot_candidate"] = nullptr;
        }

        value["pivot_destination"] = input.pivot_destination
            ? composition_fingerprint(*input.pivot_destination)
            : nlohmann::json(nullptr);

        if (input.pivot_feasibility) {
            const auto& feasibility = *input.pivot_feasibility;
            value["pivot_feasibility"] = {
                {"candidate_composition_identity", feasibility.candidate_composition_identity},
                {"source_direction_anchor_identity", feasibility.source_direction_anchor_identity},
                {"source_composition_version", feasibility.source_composition_version},
                {"gold_available", feasibility.gold_available},
                {"protected_gold_floor", feasibility.protected_gold_floor},
                {"transition_economic_cost", feasibility.transition_economic_cost},
                {"required_units", nlohmann::json::array()},
                {"observed_units", nlohmann::json::array()},
                {"required_traits", nlohmann::json::array()}
            };
            for (const auto& unit : feasibility.required_units) {
                value["pivot_feasibility"]["required_units"].push_back({
                    {"champion_id", unit.champion_id},
                    {"cost", unit.cost},
                    {"core", unit.core},
                    {"carry", unit.carry},
                    {"traits", unit.traits}
                });
            }
            for (const auto& unit : feasibility.observed_units) {
                value["pivot_feasibility"]["observed_units"].push_back({
                    {"champion_id", unit.champion_id},
                    {"owned_copies", unit.owned_copies},
                    {"star", unit.star},
                    {"shop_copies", unit.shop_copies},
                    {"pool_remaining", unit.pool_remaining}
                });
            }
            for (const auto& trait : feasibility.required_traits) {
                value["pivot_feasibility"]["required_traits"].push_back({
                    {"trait", trait.trait},
                    {"minimum_units", trait.minimum_units}
                });
            }
        } else {
            value["pivot_feasibility"] = nullptr;
        }

        // Emission sequence is deliberately excluded. It identifies recorder
        // order, not a new strategic observation.
        return value.dump();
    }

    UnifiedStrategicStateMachine machine_;
    StrategicDirectionPivotAuditRecorder recorder_;
    std::int32_t last_player_id_{-1};
    std::string last_input_fingerprint_;
    std::optional<StrategicCycleResult> last_result_;
};

} // namespace tft::strategy
