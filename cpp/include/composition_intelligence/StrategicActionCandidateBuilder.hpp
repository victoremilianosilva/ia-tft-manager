#pragma once

#include "composition_intelligence/StrategicPositionPlanner.hpp"
#include "lobby/EconomyEngine.hpp"

#include <algorithm>
#include <cmath>
#include <cstdint>
#include <limits>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

namespace tft::composition_intelligence {

struct StrategicActionCandidateBuildResult {
    std::vector<strategy::StrategicActionCandidate> candidates;
    std::vector<StrategicPositionProposal> positioning;
    std::uint32_t rejected_missing_cost{0};
    std::uint32_t rejected_ambiguous_instance{0};
    std::string status{"not_evaluated"};
    // Appended to preserve positional aggregate initialization.
    std::uint32_t rejected_missing_instance_identity{0};
    std::string buy_xp_coverage_reason{"not_evaluated"};
    std::string hold_coverage_reason{"not_evaluated"};
};

// Produces only snapshot-bound, read-only alternatives. Native masks remain the
// authority for legality; this builder never executes or mutates game state.
class StrategicActionCandidateBuilder {
public:
    StrategicActionCandidateBuildResult build(
        const strategy::StrategicSharedContext& context,
        const std::optional<ActiveComposition>& active,
        const UnitPrioritySnapshot& priorities,
        const LineupPlan& lineup,
        StrategicActionNativeSnapshot& native,
        const std::unordered_map<std::int32_t, std::int32_t>& unit_costs,
        bool retain_positioning_diagnostics = true) const {
        StrategicActionCandidateBuildResult out;
        if (native.match_id == 0 || native.player_id != context.player_id ||
            native.round != context.round || native.sequence == 0 ||
            (context.sequence > 0 && native.sequence != context.sequence) ||
            !native.alive || !context.alive || native.gold != context.gold ||
            !context.evidence.gold) {
            out.status = "invalid_or_mismatched_native_snapshot";
            return out;
        }
        if (!native.mask_generation_error.empty()) {
            out.status = "native_legality_unavailable:" + native.mask_generation_error;
            return out;
        }
        if (active && (native.composition_id != active->candidate.composition_id ||
            native.composition_version != active->version)) {
            out.status = "active_composition_identity_mismatch";
            return out;
        }
        if (active && (lineup.stale || lineup.match_id != native.match_id ||
            lineup.player_id != native.player_id || lineup.round != native.round ||
            lineup.sequence == 0 || lineup.sequence != native.sequence ||
            lineup.composition_id != native.composition_id ||
            lineup.composition_version != native.composition_version)) {
            out.status = "lineup_identity_or_sequence_mismatch";
            return out;
        }
        const auto type_enabled = [&](decision::ActionType type) {
            return native.masks.type_mask[static_cast<std::size_t>(type)] == decision::MASK_ENABLED;
        };
        const auto make_id = [&](const strategy::StrategicActionCandidate& candidate) {
            return std::to_string(native.match_id) + ":" +
                std::to_string(native.player_id) + ":" +
                std::to_string(native.sequence) + ":" +
                native.composition_id + ":" + std::to_string(native.composition_version) + ":" +
                std::to_string(static_cast<int>(candidate.kind)) + ":" +
                candidate.source_unit_uuid + ":" + std::to_string(candidate.champion_id) + ":" +
                std::to_string(candidate.shop_slot) + ":" +
                std::to_string(candidate.source_slot) + ":" +
                std::to_string(candidate.target_board_slot) + ":" +
                (candidate.source_is_bench ? "bench" : "board");
        };
        const auto attach_marginal_economy = [&](strategy::StrategicActionCandidate& candidate) {
            if (!context.evidence.gold || context.gold < 0 ||
                !std::isfinite(candidate.direct_gold_cost) ||
                candidate.direct_gold_cost <
                    static_cast<double>(std::numeric_limits<std::int32_t>::min()) ||
                candidate.direct_gold_cost >
                    static_cast<double>(std::numeric_limits<std::int32_t>::max()))
                return;

            // Compare the candidate with HOLD from the exact same native
            // snapshot. Current interest is a deterministic EconomyEngine
            // function of gold; future income and reroll/shop opportunity
            // values are deliberately not synthesized here.
            const auto gold_before = context.gold;
            const auto gold_delta = static_cast<std::int32_t>(
                std::llround(candidate.direct_gold_cost));
            const auto gold_after_wide = static_cast<std::int64_t>(gold_before) -
                static_cast<std::int64_t>(gold_delta);
            if (gold_after_wide < 0 ||
                gold_after_wide > std::numeric_limits<std::int32_t>::max())
                return;
            const auto gold_after = static_cast<std::int32_t>(gold_after_wide);
            const EconomyEngine economy;
            const auto interest_before = economy.get_interest(gold_before);
            const auto interest_after = economy.get_interest(gold_after);

            candidate.marginal_economy_evidence_available = true;
            candidate.marginal_gold_before = gold_before;
            candidate.marginal_gold_after = gold_after;
            candidate.marginal_interest_before = interest_before;
            candidate.marginal_interest_after = interest_after;
            candidate.marginal_interest_delta = interest_after - interest_before;
            candidate.marginal_cost_source =
                "native_gold+EconomyEngine::get_interest";
            candidate.marginal_cost_horizon_rounds = 1;
            candidate.marginal_cost_uncertainty = 0.0;
            candidate.lost_interest_cost = std::max<std::int32_t>(
                0, interest_before - interest_after);
            candidate.lost_interest_evidence_available = true;
        };
        const auto append = [&](strategy::StrategicActionCandidate candidate) {
            attach_marginal_economy(candidate);
            candidate.source_sequence = native.sequence;
            candidate.candidate_id = make_id(candidate);
            out.candidates.push_back(std::move(candidate));
        };

        // HOLD is always retained as a neutral comparison baseline. Its
        // executability is separate: PASS legality comes only from the native mask.
        const bool pass_legal = type_enabled(decision::ActionType::PASS);
        strategy::StrategicActionCandidate hold;
        hold.kind = strategy::StrategicActionKind::Hold;
        hold.available = pass_legal;
        hold.evidence_reason = pass_legal
            ? "explicit_neutral_baseline_pass_mask_enabled"
            : "neutral_baseline_retained_but_pass_mask_disabled";
        hold.evidence_source = "native_pass_mask";
        hold.evidence_uncertainty = 1.0;
        out.hold_coverage_reason = pass_legal
            ? "candidate_present_and_pass_legal"
            : "candidate_present_but_pass_illegal_by_native_mask";
        append(std::move(hold));

        // The native BUY_XP mask is the authority for action legality. Requiring
        // auxiliary level/xp projections here hid legal PPO alternatives whenever
        // those optional evidence fields were unavailable. Keep their quality
        // explicit, but do not suppress a candidate already proven legal by the
        // exact same native snapshot.
        if (!type_enabled(decision::ActionType::BUY_XP)) {
            out.buy_xp_coverage_reason = "action_illegal_by_native_buy_xp_mask";
        } else {
            strategy::StrategicActionCandidate candidate;
            candidate.kind = strategy::StrategicActionKind::BuyExperience;
            candidate.gold_cost = EconomyEngine::BUY_XP_COST;
            candidate.direct_gold_cost = EconomyEngine::BUY_XP_COST;
            candidate.available = context.gold >= EconomyEngine::BUY_XP_COST;
            const bool progression_context_complete =
                context.evidence.level && context.evidence.xp_to_next;
            candidate.evidence_reason = progression_context_complete
                ? "native_buy_xp_mask_with_current_progression_context"
                : "native_buy_xp_mask_auxiliary_progression_context_incomplete";
            candidate.evidence_source = "native_BUY_XP_mask+same_snapshot_gold";
            candidate.evidence_horizon_rounds = 1;
            candidate.evidence_uncertainty = progression_context_complete ? 0.0 : 0.5;
            if (!candidate.available) {
                out.buy_xp_coverage_reason = "native_mask_context_conflict_insufficient_gold";
                candidate.evidence_reason = "native_buy_xp_mask_conflicts_with_same_snapshot_gold";
            } else {
                out.buy_xp_coverage_reason = progression_context_complete
                    ? "candidate_present_legal_with_progression_context"
                    : "candidate_present_legal_auxiliary_progression_context_incomplete";
            }
            append(std::move(candidate));
        }

        // Before a composition is committed, native anchor hypotheses are the
        // only strategic target source. Permit a concrete shop BUY only when the
        // exact offer belongs to a generated anchor and the native mask allows it.
        if (!active && !context.anchor_candidates.empty() &&
            type_enabled(decision::ActionType::BUY)) {
            for (std::size_t slot = 0; slot < native.shop_champion_ids.size(); ++slot) {
                const auto id = native.shop_champion_ids[slot];
                if (id < 0 || native.masks.shop_mask[slot] != decision::MASK_ENABLED)
                    continue;
                const auto anchor = std::max_element(context.anchor_candidates.begin(),
                    context.anchor_candidates.end(), [&](const auto& left, const auto& right) {
                        const bool left_matches = left.unit.champion_id == id && left.shop_available;
                        const bool right_matches = right.unit.champion_id == id && right.shop_available;
                        if (left_matches != right_matches) return !left_matches;
                        return left.anchor_value < right.anchor_value;
                    });
                if (anchor == context.anchor_candidates.end() ||
                    anchor->unit.champion_id != id || !anchor->shop_available)
                    continue;
                const auto cost = unit_costs.find(id);
                if (cost == unit_costs.end() || cost->second < 0) {
                    ++out.rejected_missing_cost;
                    continue;
                }
                strategy::StrategicActionCandidate candidate;
                candidate.kind = strategy::StrategicActionKind::BuyUnit;
                candidate.champion_id = id;
                candidate.shop_slot = static_cast<std::int32_t>(slot);
                candidate.gold_cost = cost->second;
                candidate.direct_gold_cost = cost->second;
                candidate.expected_board_delta = std::clamp(
                    anchor->unit.board_contribution, 0.0, 1.0);
                candidate.composition_fit = std::clamp(
                    anchor->unit.composition_fit, 0.0, 1.0);
                candidate.upgrade_value = anchor->unit.copies_owned >= 2 ? 1.0 : 0.0;
                candidate.available = cost->second <= context.gold;
                candidate.evidence_reason = "native_anchor_hypothesis_and_exact_legal_shop_slot";
                candidate.evidence_source = "NativeStrategicCompositionGenerator+native_shop+native_BUY_mask";
                candidate.evidence_horizon_rounds = 1;
                candidate.evidence_uncertainty = 0.75;
                append(std::move(candidate));
            }
        }

        if (active && !lineup.stale &&
            lineup.composition_id == active->candidate.composition_id &&
            lineup.composition_version == active->version) {
            // Unit-priority evidence gates buy/sell/reroll alternatives only.
            // Positioning is independently grounded in the active composition,
            // lineup identity, native board snapshot, and current legality masks.
            if (!priorities.stale &&
                priorities.composition_id == active->candidate.composition_id &&
                priorities.composition_version == active->version) {
            std::unordered_set<std::int32_t> target_ids(
                lineup.endgame_target_ids.begin(), lineup.endgame_target_ids.end());
            std::unordered_map<std::int32_t, const UnitPriority*> by_id;
            for (const auto& unit : priorities.units)
                if (unit.champion_id >= 0) by_id[unit.champion_id] = &unit;

            for (std::size_t slot = 0; slot < native.shop_champion_ids.size(); ++slot) {
                const auto id = native.shop_champion_ids[slot];
                if (id < 0 || native.masks.shop_mask[slot] != decision::MASK_ENABLED ||
                    !target_ids.count(id)) continue;
                const auto priority = by_id.find(id);
                if (priority == by_id.end() ||
                    (priority->second->intent != UnitIntent::Seek &&
                     priority->second->intent != UnitIntent::Upgrade)) continue;
                const auto cost = unit_costs.find(id);
                if (cost == unit_costs.end() || cost->second < 0) {
                    ++out.rejected_missing_cost;
                    continue;
                }
                strategy::StrategicActionCandidate candidate;
                candidate.kind = strategy::StrategicActionKind::BuyUnit;
                candidate.champion_id = id;
                candidate.gold_cost = cost->second;
                candidate.direct_gold_cost = cost->second;
                candidate.expected_board_delta = priority->second->board_contribution;
                candidate.composition_fit = 1.0;
                candidate.upgrade_value = priority->second->target_star > 0 ? 1.0 : 0.0;
                candidate.shop_slot = static_cast<std::int32_t>(slot);
                candidate.available = cost->second <= context.gold;
                candidate.evidence_reason = "active_target_priority_and_exact_legal_shop_slot";
                candidate.evidence_source = "native_shop+UnitPriorityPlanner+native_BUY_mask";
                candidate.evidence_horizon_rounds = 1;
                candidate.evidence_uncertainty = std::clamp(1.0 - priority->second->confidence, 0.0, 1.0);
                append(std::move(candidate));
            }

            const bool has_upgrade_target = std::any_of(priorities.units.begin(),
                priorities.units.end(), [](const auto& unit) {
                    return unit.intent == UnitIntent::Seek || unit.intent == UnitIntent::Upgrade;
                });
            if (has_upgrade_target && context.gold >= EconomyEngine::REROLL_COST &&
                type_enabled(decision::ActionType::REROLL)) {
                strategy::StrategicActionCandidate candidate;
                candidate.kind = strategy::StrategicActionKind::RerollShop;
                candidate.gold_cost = EconomyEngine::REROLL_COST;
                candidate.direct_gold_cost = EconomyEngine::REROLL_COST;
                candidate.available = true;
                candidate.evidence_reason = "upgrade_target_exists_and_native_reroll_mask";
                candidate.evidence_source = "UnitPriorityPlanner+native_REROLL_mask";
                candidate.evidence_horizon_rounds = 1;
                candidate.evidence_uncertainty = 1.0; // no probability model for future shop outcomes
                append(std::move(candidate));
            }

            // Sell only a uniquely identified bench instance explicitly marked
            // SellCandidate by UnitPriorityPlanner; never choose by incidental order.
            for (const auto& priority : priorities.units) {
                const bool selected_in_lineup = std::any_of(
                    lineup.selected_board.begin(), lineup.selected_board.end(),
                    [&](const auto& slot) { return slot.champion_id == priority.champion_id; });
                if (priority.intent != UnitIntent::SellCandidate ||
                    priority.sale_restricted || priority.copies_owned >= 2 ||
                    priority.highest_star > 1 || priority.target_star > 0 ||
                    target_ids.count(priority.champion_id) || selected_in_lineup) continue;
                std::int32_t slot = -1;
                for (std::size_t i = 0; i < native.bench_champion_ids.size(); ++i) {
                    if (native.bench_champion_ids[i] != priority.champion_id) continue;
                    if (slot >= 0) { slot = -2; break; }
                    slot = static_cast<std::int32_t>(i);
                }
                if (slot == -2) { ++out.rejected_ambiguous_instance; continue; }
                if (slot < 0 || native.masks.bench_source_mask[static_cast<std::size_t>(slot)] != decision::MASK_ENABLED ||
                    !type_enabled(decision::ActionType::SELL)) continue;
                const auto& source_uuid = native.bench_unit_uuids[static_cast<std::size_t>(slot)];
                if (source_uuid.empty()) { ++out.rejected_missing_instance_identity; continue; }
                const auto cost = unit_costs.find(priority.champion_id);
                if (cost == unit_costs.end() || cost->second < 0) {
                    ++out.rejected_missing_cost;
                    continue;
                }
                strategy::StrategicActionCandidate candidate;
                candidate.kind = strategy::StrategicActionKind::SellUnit;
                candidate.champion_id = priority.champion_id;
                candidate.source_slot = slot;
                candidate.source_is_bench = true;
                candidate.source_unit_uuid = source_uuid;
                candidate.direct_gold_cost = -static_cast<double>(
                    EconomyEngine::get_sell_value(cost->second, priority.highest_star));
                candidate.available = true;
                candidate.evidence_reason = "explicit_sell_candidate_unique_bench_instance";
                candidate.evidence_source = "TransitionManager+UnitPriorityPlanner+ItemEngine+native_SELL_mask";
                candidate.evidence_horizon_rounds = 1;
                candidate.evidence_uncertainty = std::clamp(1.0 - priority.confidence, 0.0, 1.0);
                append(std::move(candidate));
            }

            }
            
            // Generate concrete, legal destinations for each owned lineup member.
            for (const auto& slot : lineup.selected_board) {
                if (slot.champion_id < 0) continue;
                const auto unit = std::find_if(active->candidate.units.begin(),
                    active->candidate.units.end(), [&](const auto& item) {
                        return item.champion_id == slot.champion_id;
                    });
                if (unit == active->candidate.units.end()) continue;
                StrategicPositionSnapshot snapshot;
                snapshot.match_id = native.match_id;
                snapshot.player_id = native.player_id;
                snapshot.round = native.round;
                snapshot.sequence = native.sequence;
                snapshot.lineup_sequence = lineup.sequence;
                snapshot.composition_id = native.composition_id;
                snapshot.composition_version = native.composition_version;
                snapshot.alive = native.alive;
                snapshot.requested_champion_id = slot.champion_id;
                snapshot.board_ids = native.board_champion_ids;
                snapshot.bench_ids = native.bench_champion_ids;
                snapshot.masks = native.masks;
                snapshot.board_unit_uuids = native.board_unit_uuids;
                snapshot.bench_unit_uuids = native.bench_unit_uuids;
                const auto positioning_role = [](UnitRole value) {
                    switch (value) {
                        case UnitRole::MainCarry: return StrategicPositionRole::MainCarry;
                        case UnitRole::SecondaryCarry: return StrategicPositionRole::SecondaryCarry;
                        case UnitRole::Frontline: return StrategicPositionRole::Frontline;
                        case UnitRole::Support: return StrategicPositionRole::Support;
                        case UnitRole::Flex: return StrategicPositionRole::Flex;
                    }
                    return StrategicPositionRole::Unknown;
                };
                // The requested champion constrains which unit may move, but
                // scoring needs every active composition role to evaluate
                // adjacent frontline support and the existing board formation.
                for (const auto& composition_unit : active->candidate.units) {
                    snapshot.composition_units.push_back({
                        composition_unit.champion_id,
                        positioning_role(composition_unit.role),
                        composition_unit.priority,
                    });
                }
                auto proposal = StrategicPositionPlanner{}.plan(snapshot);
                if (!proposal.available()) continue;
                native.requested_move_targets.push_back({
                    proposal.champion_id, proposal.target_board_slot});
                strategy::StrategicActionCandidate candidate;
                candidate.kind = strategy::StrategicActionKind::DeployOrMove;
                candidate.champion_id = proposal.champion_id;
                candidate.expected_board_delta = std::max(0.0, proposal.improvement) / 100.0;
                candidate.composition_fit = 1.0;
                candidate.source_slot = proposal.source_slot;
                candidate.source_is_bench = proposal.source_zone == StrategicPositionZone::Bench;
                candidate.source_unit_uuid = proposal.source_unit_uuid;
                const auto& current_source_uuid = candidate.source_is_bench
                    ? native.bench_unit_uuids[static_cast<std::size_t>(proposal.source_slot)]
                    : native.board_unit_uuids[static_cast<std::size_t>(proposal.source_slot)];
                if (candidate.source_unit_uuid.empty() ||
                    candidate.source_unit_uuid != current_source_uuid) {
                    ++out.rejected_missing_instance_identity;
                    continue;
                }
                candidate.target_board_slot = proposal.target_board_slot;
                candidate.available = true;
                candidate.evidence_reason = "role_aware_position_proposal_with_current_native_masks";
                candidate.evidence_source = "LineupPlanner+StrategicPositionPlanner+native_move_masks";
                candidate.evidence_horizon_rounds = 1;
                candidate.evidence_uncertainty = 0.0; // deterministic same-snapshot board-position score
                append(std::move(candidate));
                if (retain_positioning_diagnostics)
                    out.positioning.push_back(std::move(proposal));
            }
        }

        // A level-up is a progression alternative only when the exact XP
        // purchase reaches the next level and unlocks a verified owned bench
        // unit already selected by the lineup. The board contribution is the
        // same native score basis used for BUY and positioning candidates.
        if (context.evidence.level && context.evidence.xp_to_next &&
            context.level < EconomyEngine::MAX_LEVEL &&
            context.xp_to_next > 0 &&
            context.xp_to_next <= EconomyEngine::XP_PER_BUY) {
            std::unordered_set<std::string> board_instance_ids;
            bool board_identity_valid = true;
            for (const auto& uuid : native.board_unit_uuids) {
                if (uuid.empty()) continue;
                if (!board_instance_ids.insert(uuid).second) board_identity_valid = false;
            }
            const auto board_count = static_cast<std::int32_t>(board_instance_ids.size());
            if (board_identity_valid &&
                board_count == static_cast<std::int32_t>(context.level)) {
                const strategy::StrategicUnitCandidate* best_unlocked_unit = nullptr;
                const UnitPriority* best_priority = nullptr;
                for (const auto& owned : context.owned_units) {
                    if (!owned.on_bench || owned.on_board || owned.champion_id < 0 ||
                        lineup.selected_board.size() <= static_cast<std::size_t>(board_count))
                        continue;
                    const bool selected_after_level = std::any_of(
                        lineup.selected_board.begin(), lineup.selected_board.end(),
                        [&](const auto& slot) { return slot.champion_id == owned.champion_id; });
                    if (!selected_after_level) continue;
                    std::string physical_bench_uuid;
                    std::size_t matching_bench_instances = 0;
                    for (std::size_t slot = 0; slot < native.bench_champion_ids.size(); ++slot) {
                        if (native.bench_champion_ids[slot] != owned.champion_id) continue;
                        ++matching_bench_instances;
                        const auto& uuid = native.bench_unit_uuids[slot];
                        if (uuid.empty() || board_instance_ids.count(uuid) != 0 ||
                            std::count(native.bench_unit_uuids.begin(),
                                native.bench_unit_uuids.end(), uuid) != 1)
                            continue;
                        physical_bench_uuid = uuid;
                    }
                    if (matching_bench_instances != 1 || physical_bench_uuid.empty()) continue;
                    const auto priority = std::find_if(
                        priorities.units.begin(), priorities.units.end(),
                        [&](const auto& item) {
                            return item.champion_id == owned.champion_id &&
                                (item.intent == UnitIntent::Seek || item.intent == UnitIntent::Upgrade) &&
                                std::isfinite(item.confidence) && item.confidence > 0.0 &&
                                item.confidence <= 1.0 &&
                                std::isfinite(item.board_contribution) &&
                                item.board_contribution > 0.0;
                        });
                    if (priority == priorities.units.end()) continue;
                    if (!best_priority ||
                        priority->board_contribution > best_priority->board_contribution) {
                        best_unlocked_unit = &owned;
                        best_priority = &*priority;
                    }
                }
                if (best_unlocked_unit && best_priority) {
                    const auto xp = std::find_if(out.candidates.begin(), out.candidates.end(),
                        [](const auto& candidate) {
                            return candidate.kind == strategy::StrategicActionKind::BuyExperience;
                        });
                    if (xp != out.candidates.end()) {
                        xp->expected_board_delta = std::max(
                            0.0, best_priority->board_contribution);
                        xp->composition_fit = std::clamp(
                            best_unlocked_unit->composition_fit, 0.0, 1.0);
                        xp->evidence_source =
                            "EconomyEngine+UnitPriorityPlanner+LineupPlanner+native_bench_UUID";
                        xp->evidence_horizon_rounds = 1;
                        xp->evidence_uncertainty =
                            std::clamp(1.0 - best_priority->confidence, 0.0, 1.0);
                        xp->evidence_reason =
                            "xp_purchase_reaches_next_level_and_unlocks_verified_lineup_bench_unit";
                    }
                }
            }
        }

        const bool executable_alternative = std::any_of(
            out.candidates.begin(), out.candidates.end(), [](const auto& candidate) {
                return candidate.kind != strategy::StrategicActionKind::Hold && candidate.available;
            });
        const bool legal_hold = type_enabled(decision::ActionType::PASS);
        out.status = executable_alternative || legal_hold
            ? "candidates_generated"
            : "baseline_only_no_legal_actions";
        return out;
    }
};

} // namespace tft::composition_intelligence
