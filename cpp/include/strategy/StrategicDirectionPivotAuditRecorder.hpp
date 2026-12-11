#pragma once

// Best-effort, read-only in-memory recorder for the native canonical strategic cycle.
// The Viewer drains these value snapshots into its session SQLite store; this recorder
// never calls back into or mutates the planner.

#include "strategy/UnifiedStrategicStateMachine.hpp"

#include <nlohmann/json.hpp>

#include <cstdint>
#include <filesystem>
#include <map>
#include <mutex>
#include <string>
#include <utility>
#include <vector>

namespace tft::strategy {

struct StrategicCycleAuditContext {
    std::uint64_t match_id{0};
    std::int32_t player_id{-1};
    std::uint32_t round{0};
};

class StrategicDirectionPivotAuditRecorder {
public:
    struct Snapshot {
        static constexpr std::uint32_t kVersion = 2;
        std::uint32_t version{kVersion};
        std::map<std::int32_t, std::uint64_t> sequences;
        std::map<std::int32_t, std::string> last_fingerprints;
        std::vector<std::string> pending_records;
    };

    [[nodiscard]] Snapshot capture_snapshot() const {
        std::lock_guard<std::mutex> lock(mutex_);
        return Snapshot{Snapshot::kVersion, sequences_, last_fingerprints_, records_};
    }

    [[nodiscard]] static bool validate_snapshot(const Snapshot& snapshot) noexcept {
        if (snapshot.version != Snapshot::kVersion ||
            snapshot.sequences.size() != snapshot.last_fingerprints.size()) return false;
        for (const auto& [player_id, sequence] : snapshot.sequences) {
            const auto fingerprint = snapshot.last_fingerprints.find(player_id);
            if (player_id < 0 || sequence == 0 ||
                fingerprint == snapshot.last_fingerprints.end() ||
                fingerprint->second.empty()) return false;
        }
        for (const auto& record : snapshot.pending_records)
            if (record.empty()) return false;
        return true;
    }

    bool restore_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;
        auto sequences = snapshot.sequences;
        auto fingerprints = snapshot.last_fingerprints;
        auto records = snapshot.pending_records;
        std::lock_guard<std::mutex> lock(mutex_);
        sequences_.swap(sequences);
        last_fingerprints_.swap(fingerprints);
        records_.swap(records);
        return true;
    }

    explicit StrategicDirectionPivotAuditRecorder(std::filesystem::path output)
        : output_(std::move(output)) {}

    // Returns false on invalid context, duplicate evidence or serialization failure.
    // All failures are contained so callers can safely invoke this from the native runtime.
    bool append(const StrategicCycleAuditContext& context,
                const StrategicCycleInput& input,
                const StrategicCycleResult& result) noexcept {
        try {
            // An empty sink token disables optional audit serialization. The
            // state machine is still updated by its caller independently.
            if (output_.empty()) return false;
            if (context.player_id < 0 || context.match_id == 0) return false;
            std::lock_guard<std::mutex> lock(mutex_);
            const auto next_sequence = sequences_[context.player_id] + 1;
            const auto record = make_record(context, input, result, next_sequence);
            auto fingerprint_record = record;
            fingerprint_record.erase("sequence");
            // Review sequence numbers identify emissions, not new evidence.
            // Exclude them so an unchanged game snapshot cannot advance pivot
            // hysteresis merely because the engine called update_strategy again.
            if (fingerprint_record.contains("observed_context") &&
                fingerprint_record["observed_context"].is_object()) {
                fingerprint_record["observed_context"].erase("evaluation_sequence");
            }
            if (fingerprint_record.contains("shop_evidence") &&
                fingerprint_record["shop_evidence"].is_array()) {
                for (auto& offer : fingerprint_record["shop_evidence"]) {
                    if (offer.is_object()) offer.erase("source_sequence");
                }
            }
            if (fingerprint_record.contains("transition") &&
                fingerprint_record["transition"].is_object()) {
                fingerprint_record["transition"].erase("evaluation_sequence");
            }
            const auto fingerprint = fingerprint_record.dump();
            const auto previous = last_fingerprints_.find(context.player_id);
            if (previous != last_fingerprints_.end() && previous->second == fingerprint)
                return false;
            // Persisted by the Viewer through its session SQLite store.
            records_.push_back(record.dump());
            sequences_[context.player_id] = next_sequence;
            last_fingerprints_[context.player_id] = fingerprint;
            return true;
        } catch (...) {
            return false;
        }
    }

    const std::filesystem::path& output_path() const noexcept { return output_; }

    std::vector<std::string> get_records() const {
        std::lock_guard<std::mutex> lock(mutex_);
        return records_;
    }

    void clear_records() {
        std::lock_guard<std::mutex> lock(mutex_);
        records_.clear();
    }

    std::vector<std::string> drain_records() {
        std::lock_guard<std::mutex> lock(mutex_);
        std::vector<std::string> result;
        result.swap(records_);
        return result;
    }

    void reset_session() noexcept {
        try {
            std::lock_guard<std::mutex> lock(mutex_);
            sequences_.clear();
            last_fingerprints_.clear();
            records_.clear();
        } catch (...) {
        }
    }

private:
    static const char* lifecycle_name(StrategicAnchorLifecycle value) {
        switch (value) {
            case StrategicAnchorLifecycle::Empty: return "EMPTY";
            case StrategicAnchorLifecycle::Proposed: return "PROPOSED";
            case StrategicAnchorLifecycle::Active: return "ACTIVE";
            case StrategicAnchorLifecycle::Evaluating: return "EVALUATING";
            case StrategicAnchorLifecycle::Confirmed: return "CONFIRMED";
            case StrategicAnchorLifecycle::Rejected: return "REJECTED";
            case StrategicAnchorLifecycle::Invalidated: return "INVALIDATED";
        }
        return "UNKNOWN";
    }

    static const char* phase_name(StrategicCyclePhase value) {
        switch (value) {
            case StrategicCyclePhase::Exploration: return "EXPLORATION";
            case StrategicCyclePhase::CompositionActive: return "COMPOSITION_ACTIVE";
            case StrategicCyclePhase::PivotEvaluation: return "PIVOT_EVALUATION";
            case StrategicCyclePhase::PivotConfirmed: return "PIVOT_CONFIRMED";
            case StrategicCyclePhase::NoEvidence: return "NO_EVIDENCE";
            case StrategicCyclePhase::Invalidated: return "INVALIDATED";
        }
        return "UNKNOWN";
    }

    static const char* feasibility_status(PivotFeasibilityStatus value) {
        switch (value) {
            case PivotFeasibilityStatus::InsufficientEvidence: return "INSUFFICIENT_EVIDENCE";
            case PivotFeasibilityStatus::Rejected: return "REJECTED";
            case PivotFeasibilityStatus::Viable: return "VIABLE";
        }
        return "UNKNOWN";
    }

    static nlohmann::json make_record(const StrategicCycleAuditContext& context,
                                      const StrategicCycleInput& input,
                                      const StrategicCycleResult& result,
                                      std::uint64_t sequence) {
        nlohmann::json active = nullptr;
        if (result.active_composition) {
            active = {
                {"identity", result.active_composition->candidate.composition_id},
                {"version", result.active_composition->version}
            };
        }

        const auto& direction = result.anchors.direction_anchor;
        nlohmann::json direction_json = nullptr;
        if (!direction.identity.empty()) {
            direction_json = {
                {"identity", direction.identity},
                {"composition_identity", direction.composition_identity},
                {"composition_version", direction.composition_version},
                {"lifecycle", lifecycle_name(direction.lifecycle)},
                {"unit_ids", direction.reference_unit_ids},
                {"direction", direction.direction},
                {"reason", direction.reason}
            };
        }

        const auto& pivot = result.anchors.pivot_candidate;
        nlohmann::json pivot_json = nullptr;
        if (!pivot.identity.empty()) {
            pivot_json = {
                {"identity", pivot.identity},
                {"target_composition_identity", pivot.target_composition_identity},
                {"source_direction_anchor_identity", pivot.source_direction_anchor_identity},
                {"source_composition_version", pivot.source_composition_version},
                {"lifecycle", lifecycle_name(pivot.lifecycle)},
                {"unit_ids", pivot.reference_unit_ids},
                {"reason", pivot.reason}
            };
        }

        nlohmann::json support = nlohmann::json::array();
        nlohmann::json shop = nlohmann::json::array();
        nlohmann::json carry = {
            {"available", false},
            {"eligible", nullptr},
            {"champion_id", nullptr},
            {"cost", nullptr},
            {"star", nullptr},
            {"reason", "carry_evidence_unavailable"}
        };
        nlohmann::json feasibility = {
            {"status", "UNAVAILABLE"},
            {"reason", result.diagnostics.transition_reason},
            {"blockers", nlohmann::json::array()},
            {"missing_data", nlohmann::json::array()}
        };

        if (!input.pivot_feasibility) {
            for (const auto& unit : input.exploration.units) {
                support.push_back({
                    {"champion_id", unit.champion_id},
                    {"relation", unit.core_potential ? "core" : "composition"},
                    {"copies_owned", unit.copies_owned},
                    {"highest_star", unit.star},
                    {"pool_remaining", unit.pool_remaining >= 0
                        ? nlohmann::json(unit.pool_remaining) : nlohmann::json(nullptr)},
                    {"target_star", 2},
                    {"cost", unit.cost},
                    {"on_board", unit.on_board},
                    {"on_bench", unit.on_bench},
                    {"in_shop", unit.in_shop},
                    {"carry_potential", unit.carry_potential},
                    {"core_potential", unit.core_potential},
                    {"traits", unit.traits}
                });
                if (unit.in_shop) {
                    shop.push_back({
                        {"champion_id", unit.champion_id},
                        {"cost", unit.cost},
                        {"copies", 1},
                        {"source_sequence", input.evaluation_sequence}
                    });
                }
            }
            // Carry availability is observable even when no pivot is being
            // evaluated. Previously this stayed null on ordinary snapshots.
            if (!input.exploration.units.empty()) {
                carry["available"] = true;
                const DirectionDiscoveryUnit* best_carry = nullptr;
                const auto rank = [](const DirectionDiscoveryUnit& unit) {
                    return (unit.star >= 2 ? 4 : 0) +
                        (unit.cost >= 4 ? 2 : 0) +
                        (unit.copies_owned > 0 ? 1 : 0) +
                        (unit.in_shop ? 1 : 0);
                };
                for (const auto& unit : input.exploration.units) {
                    if (!unit.carry_potential) continue;
                    if (!best_carry || rank(unit) > rank(*best_carry))
                        best_carry = &unit;
                }
                if (best_carry) {
                    const bool eligible = best_carry->star >= 2 ||
                        best_carry->cost == 4 || best_carry->cost == 5;
                    carry = {
                        {"available", true},
                        {"eligible", eligible},
                        {"champion_id", best_carry->champion_id},
                        {"cost", best_carry->cost},
                        {"star", best_carry->star},
                        {"reason", best_carry->star >= 2 ? "carry_already_two_star" :
                            (best_carry->cost >= 4 ? "carry_cost_four_or_five" :
                                "carry_below_two_star_and_cost_four")}
                    };
                } else {
                    carry = {
                        {"available", true},
                        {"eligible", false},
                        {"champion_id", nullptr},
                        {"cost", nullptr},
                        {"star", nullptr},
                        {"reason", "no_carry_candidate_in_current_direction_evidence"}
                    };
                }
            }
        }

        if (input.pivot_feasibility) {
            const auto& evidence = *input.pivot_feasibility;
            const auto* evaluated = result.diagnostics.pivot_feasibility
                ? &*result.diagnostics.pivot_feasibility : nullptr;
            std::map<std::int32_t, PivotObservedUnit> observed;
            for (const auto& unit : evidence.observed_units)
                observed.emplace(unit.champion_id, unit);

            for (const auto& required : evidence.required_units) {
                const auto found = observed.find(required.champion_id);
                const auto owned = found == observed.end() ? 0 : found->second.owned_copies;
                const auto star = found == observed.end() ? 1 : found->second.star;
                const auto shop_copies = found == observed.end() ? 0 : found->second.shop_copies;
                support.push_back({
                    {"champion_id", required.champion_id},
                    {"relation", required.core ? "core" : "composition"},
                    {"copies_owned", owned},
                    {"highest_star", star},
                    {"target_star", 2},
                    {"cost", required.cost},
                    {"core", required.core},
                    {"carry", required.carry},
                    {"shop_copies", shop_copies},
                    {"pool_remaining", found == observed.end() ||
                        found->second.pool_remaining < 0
                            ? nlohmann::json(nullptr)
                            : nlohmann::json(found->second.pool_remaining)}
                });
                if (shop_copies > 0) {
                    shop.push_back({
                        {"champion_id", required.champion_id},
                        {"cost", required.cost},
                        {"copies", shop_copies},
                        {"source_sequence", input.evaluation_sequence}
                    });
                }
                if (required.carry) {
                    const bool eligible = star >= 2 || required.cost == 4 || required.cost == 5;
                    carry = {
                        {"available", true},
                        {"eligible", eligible},
                        {"champion_id", required.champion_id},
                        {"cost", required.cost},
                        {"star", star},
                        {"reason", star >= 2 ? "carry_already_two_star"
                            : (required.cost >= 4 ? "carry_cost_four_or_five"
                                                  : "carry_below_two_star_and_cost_four")}
                    };
                }
            }

            if (evaluated) {
                feasibility = {
                    {"status", feasibility_status(evaluated->status)},
                    {"reason", evaluated->reason},
                    {"blockers", evaluated->blockers},
                    {"missing_data", evaluated->missing_data},
                    {"favorable_evidence", evaluated->favorable_evidence},
                    {"traits", nlohmann::json::array()},
                    {"score", evaluated->score}
                };
                for (const auto& trait : evaluated->traits) {
                    feasibility["traits"].push_back({
                        {"trait", trait.trait},
                        {"required", trait.required},
                        {"owned", trait.owned},
                        {"reachable_with_shop", trait.reachable_with_shop},
                        {"reachable_with_pool", trait.reachable_with_pool},
                        {"reachable_with_acquisition", trait.reachable_with_acquisition},
                        {"satisfied", trait.satisfied}
                    });
                }
                if (carry.value("available", false))
                    carry["eligible"] = evaluated->carry_eligible;
            } else {
                feasibility["missing_data"].push_back("pivot_evaluation_result_unavailable");
            }
        } else if (result.phase == StrategicCyclePhase::NoEvidence) {
            feasibility["status"] = "INSUFFICIENT_EVIDENCE";
            feasibility["missing_data"].push_back("pivot_feasibility_snapshot_unavailable");
        }

        nlohmann::json transition = nullptr;
        if (result.diagnostics.pivot_confirmation &&
            result.diagnostics.pivot_confirmation->status == PivotConfirmationStatus::Confirmed &&
            result.diagnostics.pivot_confirmation->state_changed &&
            result.active_composition.has_value() &&
            !result.anchors.direction_anchor.identity.empty()) {
            transition = {
                {"source_direction_anchor_identity",
                    input.pivot_candidate ? input.pivot_candidate->source_direction_anchor_identity : ""},
                {"destination_direction_anchor_identity", result.anchors.direction_anchor.identity},
                {"previous_composition_identity", input.active_composition
                    ? nlohmann::json(input.active_composition->candidate.composition_id)
                    : nlohmann::json(nullptr)},
                {"previous_composition_version", input.pivot_candidate
                    ? nlohmann::json(input.pivot_candidate->source_composition_version)
                    : nlohmann::json(nullptr)},
                {"destination_composition_identity", result.anchors.direction_anchor.composition_identity},
                {"new_composition_version", result.anchors.direction_anchor.composition_version},
                {"evaluation_sequence", input.evaluation_sequence}
            };
        }

        return {
            {"schema_version", 2},
            {"match_id", context.match_id},
            {"sequence", sequence},
            {"player_id", context.player_id},
            {"round", context.round ? context.round :
                (input.exploration.round ? input.exploration.round : 0)},
            {"phase", phase_name(result.phase)},
            {"observed_context", {
                {"gold_available", input.exploration.gold_available},
                {"evaluation_sequence", input.evaluation_sequence}
            }},
            {"active_composition", active},
            {"direction_anchor", direction_json},
            {"pivot_candidate", pivot_json},
            {"unit_support", support},
            {"shop_evidence", shop},
            {"carry_gate", carry},
            {"feasibility", feasibility},
            {"transition", transition},
            {"reason", result.diagnostics.transition_reason},
            {"state_ownership", "native_canonical"},
            {"action_execution_enabled", false}
        };
    }

    std::filesystem::path output_;
    mutable std::mutex mutex_;
    std::map<std::int32_t, std::uint64_t> sequences_;
    std::map<std::int32_t, std::string> last_fingerprints_;
    std::vector<std::string> records_;
};

} // namespace tft::strategy
