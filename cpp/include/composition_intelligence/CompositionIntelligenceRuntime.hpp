#pragma once

#include "composition_intelligence/CompositionDiagnostics.hpp"
#include "composition_intelligence/CompositionTargetLevelPlanner.hpp"

#include <cstdint>
#include <string>
#include <utility>
#include <vector>

namespace tft::composition_intelligence {

// State and lifecycle for one player's Shadow pipeline. One instance must be
// owned by each player; no mutable planner/recorder state is shared.
class CompositionIntelligencePlayerRuntime {
public:
    struct Snapshot {
        static constexpr std::uint32_t kVersion = 3;
        std::uint32_t version{kVersion};
        ActiveCompositionManager::Snapshot active;
        CompositionTargetLevelPlan target_level_plan;
        TransitionManager::Snapshot transitions;
        CompositionDiagnosticRecorder::Snapshot recorder;
        std::vector<nlohmann::json> snapshots;
        PlannerEvidenceSnapshot planner_evidence;
        UnitPrioritySnapshot unit_priorities;
        LineupPlan lineup;
        nlohmann::json composition_candidate_set = nullptr;
        bool planner_outputs_valid{false};
        bool diagnostics_enabled{true};
        bool debug_enabled{false};
        std::uint64_t match_id{0};
        std::int32_t player_id{-1};
        std::uint32_t round{0};
        std::uint64_t player_sequence{0};
        std::uint64_t next_stage_sequence{0};
        std::string last_snapshot_fingerprint;
        std::vector<nlohmann::json> stage_trace;
    };

    [[nodiscard]] std::string composition_candidate_set_json_for(
        std::uint64_t match_id, std::int32_t player_id,
        std::uint32_t round, std::uint64_t source_sequence) const {
        if (!composition_candidate_set.is_object() ||
            composition_candidate_set.value("schema_version", 0) != 1 ||
            composition_candidate_set.value("match_id", std::uint64_t{0}) != match_id ||
            composition_candidate_set.value("player_id", -1) != player_id ||
            composition_candidate_set.value("round", std::uint32_t{0}) != round ||
            composition_candidate_set.value("source_sequence", std::uint64_t{0}) != source_sequence)
            return {};
        return composition_candidate_set.dump();
    }

    [[nodiscard]] Snapshot capture_snapshot() const {
        return Snapshot{Snapshot::kVersion, active.capture_snapshot(),
            target_level_plan, transitions.capture_snapshot(), recorder.capture_snapshot(), snapshots,
            planner_evidence, unit_priorities, lineup, composition_candidate_set, planner_outputs_valid,
            diagnostics_enabled_, debug_enabled_, match_id_, player_id_, round_,
            player_sequence_, next_stage_sequence_, last_snapshot_fingerprint_,
            stage_trace_};
    }

    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const {
        return snapshot.version == Snapshot::kVersion &&
            ActiveCompositionManager::validate_snapshot(snapshot.active) &&
            validate_target_level_plan(snapshot.target_level_plan) &&
            TransitionManager::validate_snapshot(snapshot.transitions) &&
            CompositionDiagnosticRecorder::validate_snapshot(snapshot.recorder) &&
            snapshot.snapshots.size() <= kMaxDiagnosticSnapshots &&
            (snapshot.composition_candidate_set.is_null() ||
             (snapshot.composition_candidate_set.is_object() &&
              snapshot.composition_candidate_set.value("schema_version", 0) == 1)) &&
            snapshot.player_id >= -1 &&
            ((!snapshot.last_snapshot_fingerprint.empty()) ||
             (snapshot.player_sequence == 0 && snapshot.snapshots.empty()));
    }

    bool restore_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;
        auto diagnostic_snapshots = snapshot.snapshots;
        auto stage_trace = snapshot.stage_trace;
        if (!active.restore_snapshot(snapshot.active) ||
            !transitions.restore_snapshot(snapshot.transitions) ||
            !recorder.restore_snapshot(snapshot.recorder)) return false;
        snapshots.swap(diagnostic_snapshots);
        target_level_plan = snapshot.target_level_plan;
        planner_evidence = snapshot.planner_evidence;
        unit_priorities = snapshot.unit_priorities;
        lineup = snapshot.lineup;
        composition_candidate_set = snapshot.composition_candidate_set;
        planner_outputs_valid = snapshot.planner_outputs_valid;
        diagnostics_enabled_ = snapshot.diagnostics_enabled;
        debug_enabled_ = snapshot.debug_enabled;
        match_id_ = snapshot.match_id;
        player_id_ = snapshot.player_id;
        round_ = snapshot.round;
        player_sequence_ = snapshot.player_sequence;
        next_stage_sequence_ = snapshot.next_stage_sequence;
        last_snapshot_fingerprint_ = snapshot.last_snapshot_fingerprint;
        stage_trace_.swap(stage_trace);
        return true;
    }

    ActiveCompositionManager active;
    // Target level has its own lifecycle/version and never mutates the active
    // composition or follows economic strategy changes implicitly.
    CompositionTargetLevelPlan target_level_plan;
    TransitionManager transitions;
    CompositionDiagnosticRecorder recorder;
    std::vector<nlohmann::json> snapshots;
    // Latest canonical planner outputs are retained for same-snapshot consumers.
    PlannerEvidenceSnapshot planner_evidence;
    UnitPrioritySnapshot unit_priorities;
    LineupPlan lineup;
    // Versioned same-snapshot alternatives for the PPO composition head.
    // Null means unavailable; an empty candidate array is an observed empty set.
    nlohmann::json composition_candidate_set = nullptr;
    bool planner_outputs_valid{false};
    static constexpr std::size_t kMaxDiagnosticSnapshots = 4096;

    void begin_cycle(std::uint64_t match_id, std::int32_t player_id,
                     std::uint32_t round, bool diagnostics_enabled = true,
                     bool debug_enabled = false,
                     nlohmann::json current_composition_candidate_set = nullptr) {
        diagnostics_enabled_ = diagnostics_enabled;
        debug_enabled_ = diagnostics_enabled && debug_enabled;
        match_id_ = match_id;
        player_id_ = player_id;
        round_ = round;
        stage_trace_.clear();
        next_stage_sequence_ = 0;
        planner_evidence = PlannerEvidenceSnapshot{};
        unit_priorities = UnitPrioritySnapshot{};
        lineup = LineupPlan{};
        composition_candidate_set = std::move(current_composition_candidate_set);
        planner_outputs_valid = false;
    }

    void mark_stage(std::string name, std::string status, std::string reason = {},
                    const std::optional<ActiveComposition>& active_composition = std::nullopt) {
        if (!debug_enabled_) return;
        nlohmann::json stage = {
            {"stage", std::move(name)},
            {"status", std::move(status)},
            {"reason", std::move(reason)},
            {"stage_sequence", ++next_stage_sequence_},
            {"composition_id", active_composition
                ? active_composition->candidate.composition_id : std::string{}},
            {"composition_version", active_composition
                ? active_composition->version : std::uint64_t{0}}
        };
        stage_trace_.push_back(std::move(stage));
    }

    std::uint64_t next_player_sequence() const noexcept {
        return player_sequence_ + 1;
    }

    // Attach a deterministic execution trace and stable player/match identity.
    // Duplicate snapshots are detected after removing wall-clock/global sequence
    // fields, so repeated evaluation of unchanged state does not flood the log.
    bool append_snapshot(nlohmann::json snapshot) {
        if (!diagnostics_enabled_) return false;
        snapshot["match_id"] = match_id_;
        snapshot["player_id"] = player_id_;
        snapshot["round"] = round_;
        snapshot["player_sequence"] = next_player_sequence();
        if (debug_enabled_) {
            snapshot["runtime_execution"] = {
                {"stages", stage_trace_}
            };
        }

        auto canonical = snapshot;
        canonical.erase("sequence");
        canonical.erase("player_sequence");
        canonical.erase("timestamp_unix_ms");
        const auto fingerprint = canonical.dump();
        if (fingerprint == last_snapshot_fingerprint_) return false;

        last_snapshot_fingerprint_ = fingerprint;
        ++player_sequence_;
        if (snapshots.size() >= kMaxDiagnosticSnapshots) snapshots.erase(snapshots.begin());
        snapshots.push_back(std::move(snapshot));
        return true;
    }

    void reset() {
        active.reset();
        target_level_plan = CompositionTargetLevelPlan{};
        transitions = TransitionManager{};
        recorder = CompositionDiagnosticRecorder{};
        snapshots.clear();
        planner_evidence = PlannerEvidenceSnapshot{};
        unit_priorities = UnitPrioritySnapshot{};
        lineup = LineupPlan{};
        composition_candidate_set = nullptr;
        planner_outputs_valid = false;
        match_id_ = 0;
        player_id_ = -1;
        round_ = 0;
        player_sequence_ = 0;
        next_stage_sequence_ = 0;
        last_snapshot_fingerprint_.clear();
        stage_trace_.clear();
        diagnostics_enabled_ = false;
        debug_enabled_ = false;
    }

private:
    static bool validate_target_level_plan(const CompositionTargetLevelPlan& plan) {
        if (plan.evidence_current && !plan.valid) return false;
        if (plan.valid) {
            return plan.target_level >= 1 && plan.target_level <= 10 &&
                !plan.composition_id.empty() && plan.composition_version > 0 &&
                plan.version > 0 && plan.selected_round > 0 &&
                plan.evaluated_round >= plan.selected_round &&
                !plan.provenance.empty();
        }
        return plan.target_level == 0;
    }

    bool diagnostics_enabled_{true};
    bool debug_enabled_{false};
    std::uint64_t match_id_{0};
    std::int32_t player_id_{-1};
    std::uint32_t round_{0};
    std::uint64_t player_sequence_{0};
    std::uint64_t next_stage_sequence_{0};
    std::string last_snapshot_fingerprint_;
    std::vector<nlohmann::json> stage_trace_;
};

} // namespace tft::composition_intelligence
