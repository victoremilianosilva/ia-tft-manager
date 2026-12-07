#pragma once

#include "decision/DecisionTypes.hpp"
#include "lobby/NativeOpportunityContext.hpp"
#include "lobby/TftEngine.hpp"
#include "strategy/NativeOpportunityEnumerator.hpp"

#include <algorithm>
#include <array>
#include <cstdint>
#include <iomanip>
#include <memory>
#include <optional>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

#include <nlohmann/json.hpp>

namespace tft::counterfactual {

// One branch is either the action actually selected by the policy/log or a
// factual competing action enumerated from the source decision snapshot.
struct ReplayBranchAction final {
    std::string candidate_id;
    PlayerAction action{};
    bool observed{false};
    std::optional<std::int32_t> direct_gold_cost;
    std::optional<std::int32_t> lost_interest_cost;
};

struct ReplayPlayerMetrics final {
    std::int32_t gold{0};
    std::int32_t interest_if_resolved_now{0};
    std::int32_t level{0};
    std::int32_t xp{0};
    double hp{0.0};
    bool alive{false};
    double board_power{0.0};
    double board_quality{0.0};
    double synergy_score{0.0};
    double positioning_score{0.0};
    std::uint32_t board_unit_count{0};
    std::uint32_t bench_unit_count{0};
    std::int64_t owned_copy_equivalent{0};
    std::int64_t copies_toward_next_star{0};
    std::int32_t highest_star{0};
    std::uint32_t concrete_legal_opportunity_count{0};
    bool legal_opportunity_count_available{false};
};

struct ReplayBranchReport final {
    std::string candidate_id;
    bool observed{false};
    bool handler_applied{false};
    bool horizon_reached{false};
    std::string status{"not_started"};
    std::string action_event_id;
    std::array<std::int32_t, kActionComponents> action_values{};
    std::optional<std::int32_t> direct_gold_cost;
    std::optional<std::int32_t> lost_interest_cost;
    std::uint64_t source_player_decision_sequence{0};
    std::uint64_t valid_through_player_decision_sequence{0};
    std::uint64_t final_player_decision_sequence{0};
    std::uint32_t decisions_elapsed{0};
    std::string source_audit_fingerprint;
    std::string final_audit_projection_fingerprint;
    ReplayPlayerMetrics final_metrics;
    std::vector<std::string> event_ids;
};

struct ReplayEvidenceDelta final {
    std::string evidence_id;
    std::string metric;
    std::string owner;
    double observed_delta{0.0};
    double alternative_delta{0.0};
    double alternative_minus_observed{0.0};
    bool eligible_for_opportunity_cost{false};
    std::string valuation_status;
};

struct CounterfactualReplayReport final {
    std::string contract_id{"tft.counterfactual-replay-report"};
    std::uint32_t contract_version{1};
    std::string engine_instance_id;
    std::uint64_t episode_id{0};
    std::uint64_t source_snapshot_sequence{0};
    std::int32_t player_id{-1};
    std::uint64_t source_player_decision_sequence{0};
    std::uint32_t horizon_decisions{0};
    std::string continuation_policy{"fixed_pass_forced_anvil"};
    std::uint32_t source_round{0};
    std::uint32_t source_stage{0};
    std::string source_audit_fingerprint;
    ReplayPlayerMetrics source_metrics;
    bool complete{false};
    std::string status{"invalid"};
    std::vector<ReplayBranchReport> branches;
    std::vector<ReplayEvidenceDelta> evidence_deltas;

    [[nodiscard]] nlohmann::json to_json() const {
        nlohmann::json output{
            {"contract_id", contract_id},
            {"contract_version", contract_version},
            {"engine_instance_id", engine_instance_id},
            {"episode_id", episode_id},
            {"source_snapshot_sequence", source_snapshot_sequence},
            {"player_id", player_id},
            {"source_player_decision_sequence", source_player_decision_sequence},
            {"horizon_decisions", horizon_decisions},
            {"continuation_policy", continuation_policy},
            {"source_round", source_round},
            {"source_stage", source_stage},
            {"source_audit_fingerprint", source_audit_fingerprint},
            {"source_metrics", {
                {"gold", source_metrics.gold},
                {"interest_if_resolved_now", source_metrics.interest_if_resolved_now},
                {"level", source_metrics.level},
                {"xp", source_metrics.xp},
                {"hp", source_metrics.hp},
                {"alive", source_metrics.alive},
                {"board_power", source_metrics.board_power},
                {"board_quality", source_metrics.board_quality},
                {"owned_copy_equivalent", source_metrics.owned_copy_equivalent},
                {"copies_toward_next_star", source_metrics.copies_toward_next_star},
                {"highest_star", source_metrics.highest_star},
                {"board_unit_count", source_metrics.board_unit_count},
                {"bench_unit_count", source_metrics.bench_unit_count},
                {"concrete_legal_opportunity_count", source_metrics.concrete_legal_opportunity_count},
                {"legal_opportunity_count_available", source_metrics.legal_opportunity_count_available}
            }},
            {"complete", complete},
            {"status", status},
            {"branches", nlohmann::json::array()},
            {"evidence_deltas", nlohmann::json::array()},
            {"reward_activation_allowed", false},
            {"scalar_opportunity_cost", nullptr}
        };
        for (const auto& branch : branches) {
            const auto& m = branch.final_metrics;
            output["branches"].push_back({
                {"candidate_id", branch.candidate_id},
                {"observed", branch.observed},
                {"handler_applied", branch.handler_applied},
                {"horizon_reached", branch.horizon_reached},
                {"status", branch.status},
                {"action_event_id", branch.action_event_id},
                {"action_values", branch.action_values},
                {"direct_gold_cost", branch.direct_gold_cost.has_value()
                    ? nlohmann::json(*branch.direct_gold_cost) : nlohmann::json(nullptr)},
                {"lost_interest_cost", branch.lost_interest_cost.has_value()
                    ? nlohmann::json(*branch.lost_interest_cost) : nlohmann::json(nullptr)},
                {"source_player_decision_sequence", branch.source_player_decision_sequence},
                {"valid_through_player_decision_sequence", branch.valid_through_player_decision_sequence},
                {"final_player_decision_sequence", branch.final_player_decision_sequence},
                {"decisions_elapsed", branch.decisions_elapsed},
                {"source_audit_fingerprint", branch.source_audit_fingerprint},
                {"final_audit_projection_fingerprint", branch.final_audit_projection_fingerprint},
                {"metrics", {
                    {"gold", m.gold},
                    {"interest_if_resolved_now", m.interest_if_resolved_now},
                    {"level", m.level},
                    {"xp", m.xp},
                    {"hp", m.hp},
                    {"alive", m.alive},
                    {"board_power", m.board_power},
                    {"board_quality", m.board_quality},
                    {"synergy_score", m.synergy_score},
                    {"positioning_score", m.positioning_score},
                    {"board_unit_count", m.board_unit_count},
                    {"bench_unit_count", m.bench_unit_count},
                    {"owned_copy_equivalent", m.owned_copy_equivalent},
                    {"copies_toward_next_star", m.copies_toward_next_star},
                    {"highest_star", m.highest_star},
                    {"board_unit_count", m.board_unit_count},
                    {"bench_unit_count", m.bench_unit_count},
                    {"concrete_legal_opportunity_count", m.concrete_legal_opportunity_count},
                    {"legal_opportunity_count_available", m.legal_opportunity_count_available}
                }},
                {"event_ids", branch.event_ids}
            });
        }
        for (const auto& delta : evidence_deltas) {
            output["evidence_deltas"].push_back({
                {"evidence_id", delta.evidence_id},
                {"metric", delta.metric},
                {"owner", delta.owner},
                {"observed_delta", delta.observed_delta},
                {"alternative_delta", delta.alternative_delta},
                {"alternative_minus_observed", delta.alternative_minus_observed},
                {"eligible_for_opportunity_cost", delta.eligible_for_opportunity_cost},
                {"valuation_status", delta.valuation_status}
            });
        }
        return output;
    }
};

// Offline-only, sequential counterfactual execution. Every branch restores the
// same owning checkpoint before applying its first action. Continuation uses
// PASS for every player except a native forced-anvil choice that makes PASS
// illegal; no Evaluator/PPO recommendation or branch-specific policy decision
// contaminates the comparison.
class CounterfactualReplayRunner final {
public:
    [[nodiscard]] CounterfactualReplayReport run(
        TFTEngine& engine,
        const std::shared_ptr<const TFTEngine::CounterfactualSnapshot>& checkpoint,
        const AuditSnapshot& source,
        std::int32_t player_id,
        const std::array<PlayerAction, kPlayersPerLobby>& observed_joint_actions,
        const std::vector<ReplayBranchAction>& branch_actions,
        std::uint32_t horizon_decisions
    ) const {
        if (!checkpoint || player_id < 0 ||
            player_id >= static_cast<std::int32_t>(kPlayersPerLobby) ||
            horizon_decisions == 0 || horizon_decisions > 4096 || branch_actions.empty()) {
            throw std::invalid_argument("counterfactual replay input is incomplete");
        }
        if (source.engine_instance_id.empty() ||
            source.engine_instance_id != engine.engine_instance_id() ||
            source.episode_id != engine.episode_id() ||
            source.players[static_cast<std::size_t>(player_id)].player_id != player_id ||
            source.player_decision_sequences[static_cast<std::size_t>(player_id)] == 0) {
            throw std::invalid_argument("source audit identity does not match the live Engine");
        }

        std::unordered_set<std::string> candidate_ids;
        std::size_t observed_count = 0;
        for (const auto& branch : branch_actions) {
            if (branch.candidate_id.empty() ||
                !candidate_ids.insert(branch.candidate_id).second) {
                throw std::invalid_argument("branch candidate ids must be non-empty and unique");
            }
            observed_count += branch.observed ? 1U : 0U;
        }
        if (observed_count != 1) {
            throw std::invalid_argument("exactly one branch must represent the observed action");
        }

        CounterfactualReplayReport report;
        report.engine_instance_id = source.engine_instance_id;
        report.episode_id = source.episode_id;
        report.source_snapshot_sequence = source.snapshot_sequence;
        report.player_id = player_id;
        report.source_player_decision_sequence =
            source.player_decision_sequences[static_cast<std::size_t>(player_id)];
        report.horizon_decisions = horizon_decisions;
        report.source_round = source.round;
        report.source_stage = source.stage;
        report.source_audit_fingerprint = fingerprint(source, player_id);
        report.source_metrics = metrics(source.players[static_cast<std::size_t>(player_id)]);

        // Capture the baseline opportunity count from the same published native
        // decision owner as the source audit. Without this baseline, reporting
        // the branch's final count as a "delta" would silently compare a count
        // to zero and inflate the residual evidence.
        auto source_owner = std::make_shared<NativeDecisionState>();
        source_owner->semantic_projection = engine.get_semantic_projection();
        source_owner->action_masks = engine.get_action_masks();
        source_owner->audit_snapshot = std::make_shared<AuditSnapshot>(source);
        const NativeOpportunityContext source_context(source_owner, player_id);
        if (source_context.engine_instance_id() != source.engine_instance_id ||
            source_context.episode_id() != source.episode_id ||
            source_context.snapshot_sequence() != source.snapshot_sequence ||
            source_context.player_decision_sequence() !=
                source.player_decision_sequences[static_cast<std::size_t>(player_id)]) {
            throw std::invalid_argument("source native opportunity context does not match audit");
        }
        report.source_metrics.concrete_legal_opportunity_count =
            static_cast<std::uint32_t>(
                strategy::NativeOpportunityEnumerator{}.enumerate(source_context).size());
        report.source_metrics.legal_opportunity_count_available = true;

        for (const auto& branch_action : branch_actions) {
            if (!engine.restore_counterfactual_snapshot(*checkpoint)) {
                throw std::runtime_error("failed to restore source checkpoint before branch");
            }
            const auto restored_source = engine.get_audit_snapshot();
            if (!same_source_identity(source, restored_source, player_id)) {
                throw std::runtime_error("restored checkpoint does not match source decision identity");
            }

            ReplayBranchReport branch;
            branch.candidate_id = branch_action.candidate_id;
            branch.observed = branch_action.observed;
            branch.source_player_decision_sequence =
                report.source_player_decision_sequence;
            branch.valid_through_player_decision_sequence =
                report.source_player_decision_sequence;
            branch.action_values = branch_action.action.values;
            branch.direct_gold_cost = branch_action.direct_gold_cost;
            branch.lost_interest_cost = branch_action.lost_interest_cost;
            branch.source_audit_fingerprint = report.source_audit_fingerprint;

            // Preserve every other player's factual action from the observed
            // joint transition; only the acting player's action is replaced.
            auto actions = observed_joint_actions;
            actions[static_cast<std::size_t>(player_id)] = branch_action.action;
            const auto preflight = engine.validate_actions(actions);
            const bool joint_batch_accepted = std::all_of(
                preflight.begin(), preflight.end(),
                [](const ActionOutcomeEvent& outcome) {
                    return outcome.preflight_accepted;
                });
            if (!joint_batch_accepted) {
                branch.status = "observed_joint_action_batch_rejected_by_native_preflight";
                branch.final_player_decision_sequence =
                    report.source_player_decision_sequence;
                report.branches.push_back(std::move(branch));
                continue;
            }

            auto transition = engine.step(actions, false, false, true);
            const auto player_index = static_cast<std::size_t>(player_id);
            const auto& initial_outcome = transition.action_outcome_events[player_index];
            branch.action_event_id = initial_outcome.event_id;
            branch.handler_applied = initial_outcome.handler_applied;
            if (!branch.direct_gold_cost.has_value() && initial_outcome.action_cost > 0) {
                branch.direct_gold_cost = initial_outcome.action_cost;
            }
            if (!branch.lost_interest_cost.has_value() && branch.direct_gold_cost.has_value()) {
                const auto source_gold = source.players[player_index].gold;
                if (*branch.direct_gold_cost >= 0 && *branch.direct_gold_cost <= source_gold) {
                    const EconomyEngine economy;
                    branch.lost_interest_cost = std::max<std::int32_t>(0,
                        economy.get_interest(source_gold) -
                        economy.get_interest(source_gold - *branch.direct_gold_cost));
                }
            }
            append_events(branch, transition);
            if (!branch.handler_applied) {
                branch.status = "native_action_handler_not_applied";
                const auto final_state = engine.get_audit_snapshot();
                finish_branch(branch, final_state, transition, player_id);
                report.branches.push_back(std::move(branch));
                continue;
            }

            auto final_state = engine.get_audit_snapshot();
            std::uint32_t steps = 1;
            const std::uint32_t max_steps = horizon_decisions + 8U;
            while (!transition.lobby_done &&
                   final_state.player_decision_sequences[player_index] -
                       report.source_player_decision_sequence < horizon_decisions &&
                   steps < max_steps) {
                transition = engine.step(pass_actions(engine), false, false, true);
                append_events(branch, transition);
                final_state = engine.get_audit_snapshot();
                ++steps;
            }
            finish_branch(branch, final_state, transition, player_id);
            branch.horizon_reached =
                branch.decisions_elapsed >= horizon_decisions;
            branch.status = branch.horizon_reached
                ? "completed"
                : (transition.lobby_done ? "lobby_ended_before_horizon"
                                         : "continuation_did_not_reach_horizon");
            report.branches.push_back(std::move(branch));
        }

        const auto observed = std::find_if(
            report.branches.begin(), report.branches.end(),
            [](const ReplayBranchReport& branch) { return branch.observed; });
        const bool all_complete = observed != report.branches.end() &&
            observed->status == "completed" &&
            std::all_of(report.branches.begin(), report.branches.end(),
                [](const ReplayBranchReport& branch) {
                    return branch.status == "completed" && branch.handler_applied;
                });
        if (all_complete) {
            for (const auto& alternative : report.branches) {
                if (alternative.observed) continue;
                append_deltas(report, *observed, alternative);
            }
        }
        report.complete = all_complete;
        report.status = all_complete
            ? "complete_raw_evidence_only"
            : "incomplete_or_unavailable_branch";
        return report;
    }

    // Convenience entry point: derive every competing branch from the exact
    // currently published semantic facts and native masks. The caller must
    // keep the Engine at this decision boundary until this method returns.
    [[nodiscard]] CounterfactualReplayReport run_from_native_decision(
        TFTEngine& engine,
        const std::shared_ptr<const TFTEngine::CounterfactualSnapshot>& checkpoint,
        const AuditSnapshot& source,
        std::int32_t player_id,
        const std::array<PlayerAction, kPlayersPerLobby>& observed_joint_actions,
        std::uint32_t horizon_decisions
    ) const {
        if (player_id < 0 ||
            player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) {
            throw std::invalid_argument("player_id is outside the lobby");
        }
        auto owner = std::make_shared<NativeDecisionState>();
        owner->semantic_projection = engine.get_semantic_projection();
        owner->action_masks = engine.get_action_masks();
        owner->audit_snapshot = std::make_shared<AuditSnapshot>(source);
        const NativeOpportunityContext context(owner, player_id);
        if (context.engine_instance_id() != source.engine_instance_id ||
            context.episode_id() != source.episode_id ||
            context.snapshot_sequence() != source.snapshot_sequence ||
            context.player_decision_sequence() !=
                source.player_decision_sequences[static_cast<std::size_t>(player_id)]) {
            throw std::invalid_argument("native decision context does not match source audit");
        }

        std::vector<ReplayBranchAction> branches;
        const auto& selected_action = observed_joint_actions[static_cast<std::size_t>(player_id)];
        branches.push_back({"observed:selected-action", selected_action, true});
        const auto alternatives = strategy::NativeOpportunityEnumerator{}.enumerate(context);
        for (const auto& alternative : alternatives) {
            if (alternative.action.values == selected_action.values) continue;
            branches.push_back({alternative.candidate_id, alternative.action, false,
                alternative.direct_gold_cost, alternative.lost_interest_cost});
        }
        return run(engine, checkpoint, source, player_id, observed_joint_actions,
            branches, horizon_decisions);
    }

private:
    static std::array<PlayerAction, kPlayersPerLobby> pass_actions(TFTEngine& engine) {
        std::array<PlayerAction, kPlayersPerLobby> actions{};
        const auto masks = engine.get_action_masks();
        for (std::size_t player = 0; player < actions.size(); ++player) {
            actions[player].values = {
                static_cast<std::int32_t>(decision::ActionType::PASS), 0, 0, 0, 0, 0
            };
            const auto& mask = masks[player];
            if (mask.type_mask[static_cast<std::size_t>(decision::ActionType::PASS)] == 1) {
                continue;
            }

            const auto enabled_types = std::count(mask.type_mask.begin(), mask.type_mask.end(), 1);
            const auto anvil_type = static_cast<std::size_t>(decision::ActionType::EQUIP_FROM_INVENTORY);
            if (anvil_type >= mask.type_mask.size() || mask.type_mask[anvil_type] != 1 ||
                enabled_types != 1 || mask.item_target_mask[0] != 1) {
                throw std::runtime_error(
                    "Fixed continuation cannot PASS and no exclusive native forced-anvil action applies.");
            }
            const auto option = std::find(mask.item_inventory_mask.begin(),
                mask.item_inventory_mask.end(), 1);
            if (option == mask.item_inventory_mask.end()) {
                throw std::runtime_error("Forced anvil continuation has no legal inventory option.");
            }
            const auto index = static_cast<std::int32_t>(
                std::distance(mask.item_inventory_mask.begin(), option));
            actions[player].values = {
                static_cast<std::int32_t>(decision::ActionType::EQUIP_FROM_INVENTORY),
                index, 0, 0, 0, 0
            };
        }
        return actions;
    }

    static bool same_source_identity(
        const AuditSnapshot& expected,
        const AuditSnapshot& actual,
        std::int32_t player_id
    ) {
        const auto index = static_cast<std::size_t>(player_id);
        return expected.engine_instance_id == actual.engine_instance_id &&
            expected.episode_id == actual.episode_id &&
            expected.snapshot_sequence == actual.snapshot_sequence &&
            expected.player_decision_sequences == actual.player_decision_sequences &&
            expected.round == actual.round && expected.stage == actual.stage &&
            actual.players[index].player_id == player_id;
    }

    static void append_events(ReplayBranchReport& branch, const StepResult& transition) {
        const auto add = [&](const std::string& id) {
            if (!id.empty() &&
                std::find(branch.event_ids.begin(), branch.event_ids.end(), id) ==
                    branch.event_ids.end()) {
                branch.event_ids.push_back(id);
            }
        };
        for (const auto& event : transition.temporal_events) add(event.event_id);
        for (const auto& event : transition.action_outcome_events) add(event.event_id);
    }

    static void finish_branch(
        ReplayBranchReport& branch,
        const AuditSnapshot& final_state,
        const StepResult& last_transition,
        std::int32_t player_id
    ) {
        const auto index = static_cast<std::size_t>(player_id);
        branch.final_player_decision_sequence =
            final_state.player_decision_sequences[index];
        const auto elapsed = branch.final_player_decision_sequence -
            branch.source_player_decision_sequence;
        branch.decisions_elapsed = static_cast<std::uint32_t>(
            std::min<std::uint64_t>(elapsed, std::numeric_limits<std::uint32_t>::max()));
        branch.final_audit_projection_fingerprint = fingerprint(final_state, player_id);
        branch.final_metrics = metrics(final_state.players[index]);
        if (last_transition.native_decision_state) {
            try {
                const NativeOpportunityContext context(
                    last_transition.native_decision_state, player_id);
                branch.final_metrics.concrete_legal_opportunity_count =
                    static_cast<std::uint32_t>(
                        strategy::NativeOpportunityEnumerator{}.enumerate(context).size());
                branch.final_metrics.legal_opportunity_count_available = true;
            } catch (const std::exception&) {
                branch.final_metrics.legal_opportunity_count_available = false;
            }
        }
    }

    static ReplayPlayerMetrics metrics(const AuditPlayerSnapshot& player) {
        ReplayPlayerMetrics result;
        result.gold = player.gold;
        result.interest_if_resolved_now = player.interest_if_resolved_now;
        result.level = player.level;
        result.xp = player.xp;
        result.hp = player.hp;
        result.alive = player.alive;
        result.board_power = player.board_power;
        result.board_quality = player.board_quality_score;
        result.synergy_score = player.synergy_score;
        result.positioning_score = player.positioning_score;
        for (const auto& unit : player.board) {
            result.board_unit_count += unit.occupied ? 1U : 0U;
        }
        for (const auto& unit : player.bench) {
            result.bench_unit_count += unit.occupied ? 1U : 0U;
        }
        for (const auto& progress : player.strategic_state.unit_copy_progress) {
            result.owned_copy_equivalent += progress.owned_copy_equivalent;
            result.copies_toward_next_star += progress.copies_toward_next_star;
            result.highest_star = std::max(result.highest_star, progress.highest_star);
        }
        return result;
    }

    static std::string fingerprint(const AuditSnapshot& snapshot, std::int32_t player_id) {
        const auto& player = snapshot.players[static_cast<std::size_t>(player_id)];
        std::ostringstream canonical;
        canonical << snapshot.engine_instance_id << '|'
                  << snapshot.episode_id << '|'
                  << snapshot.snapshot_sequence << '|'
                  << snapshot.player_decision_sequences[static_cast<std::size_t>(player_id)]
                  << '|' << snapshot.round << '|' << snapshot.stage << '|'
                  << player.gold << '|' << player.level << '|' << player.xp << '|'
                  << std::setprecision(17) << player.hp << '|'
                  << player.board_power << '|' << player.board_quality_score << '|'
                  << player.synergy_score << '|' << player.positioning_score;
        for (const auto& unit : player.board) {
            canonical << "|b:" << unit.occupied << ':' << unit.uuid << ':'
                      << unit.champion_internal_id << ':' << unit.star;
        }
        for (const auto& unit : player.bench) {
            canonical << "|n:" << unit.occupied << ':' << unit.uuid << ':'
                      << unit.champion_internal_id << ':' << unit.star;
        }
        for (const auto& progress : player.strategic_state.unit_copy_progress) {
            canonical << "|u:" << progress.champion_internal_id << ':'
                      << progress.owned_copy_equivalent << ':'
                      << progress.copies_toward_next_star << ':'
                      << progress.highest_star;
        }
        std::uint64_t hash = 14695981039346656037ULL;
        for (const unsigned char value : canonical.str()) {
            hash ^= value;
            hash *= 1099511628211ULL;
        }
        std::ostringstream output;
        output << std::hex << std::setw(16) << std::setfill('0') << hash;
        return output.str();
    }

    static void append_deltas(
        CounterfactualReplayReport& report,
        const ReplayBranchReport& observed,
        const ReplayBranchReport& alternative
    ) {
        const auto observed_metrics = metrics_delta(observed, report.source_metrics);
        const auto alternative_metrics = metrics_delta(alternative, report.source_metrics);
        const auto add = [&](const std::string& metric, const std::string& owner,
                             double observed_delta, double alternative_delta,
                             bool eligible, const std::string& valuation) {
            ReplayEvidenceDelta item;
            item.evidence_id = report.source_audit_fingerprint + ":" +
                alternative.candidate_id + ":" + metric;
            item.metric = metric;
            item.owner = owner;
            item.observed_delta = observed_delta;
            item.alternative_delta = alternative_delta;
            item.alternative_minus_observed = alternative_delta - observed_delta;
            item.eligible_for_opportunity_cost = eligible;
            item.valuation_status = valuation;
            report.evidence_deltas.push_back(std::move(item));
        };

        // Gold, interest and realized board quality already belong to their
        // existing reward owners. They are reported for attribution, never
        // credited again as opportunity cost.
        add("gold", "economic_reward", observed_metrics[0], alternative_metrics[0],
            false, "already_owned_by_economic_reward");
        add("interest_if_resolved_now", "economic_reward", observed_metrics[1],
            alternative_metrics[1], false, "diagnostic_only_not_realized_interest");
        add("board_quality", "board_quality_reward", observed_metrics[2],
            alternative_metrics[2], false, "already_owned_by_board_quality_reward");
        add("board_power", "board_quality_reward", observed_metrics[3],
            alternative_metrics[3], false, "already_owned_by_board_quality_reward");
        add("owned_copy_equivalent", "opportunity_cost_residual",
            observed_metrics[4], alternative_metrics[4], true,
            "unvalued_raw_delta_only");
        add("copies_toward_next_star", "opportunity_cost_residual",
            observed_metrics[5], alternative_metrics[5], true,
            "unvalued_raw_delta_only");
        add("final_legal_opportunity_count", "opportunity_cost_residual",
            observed_metrics[6], alternative_metrics[6],
            report.source_metrics.legal_opportunity_count_available &&
                observed.final_metrics.legal_opportunity_count_available &&
                alternative.final_metrics.legal_opportunity_count_available,
            "unvalued_raw_delta_only");
        add("hp", "survival_placement_reward", observed_metrics[7],
            alternative_metrics[7], false, "already_owned_by_survival_placement_reward");
    }

    // Raw branch deltas are measured from the common source state. No weights,
    // strategic score, reward coefficient or scalar opportunity cost is inferred.
    static std::array<double, 8> metrics_delta(
        const ReplayBranchReport& branch,
        const ReplayPlayerMetrics& source
    ) {
        const auto& m = branch.final_metrics;
        return {
            static_cast<double>(m.gold - source.gold),
            static_cast<double>(m.interest_if_resolved_now - source.interest_if_resolved_now),
            m.board_quality - source.board_quality,
            m.board_power - source.board_power,
            static_cast<double>(m.owned_copy_equivalent - source.owned_copy_equivalent),
            static_cast<double>(m.copies_toward_next_star - source.copies_toward_next_star),
            m.legal_opportunity_count_available && source.legal_opportunity_count_available
                ? static_cast<double>(m.concrete_legal_opportunity_count) -
                    static_cast<double>(source.concrete_legal_opportunity_count)
                : 0.0,
            m.hp - source.hp
        };
    }
};

} // namespace tft::counterfactual
