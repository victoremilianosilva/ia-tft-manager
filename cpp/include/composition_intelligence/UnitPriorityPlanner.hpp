#pragma once

#include "composition_intelligence/CompositionEvaluation.hpp"
#include "composition_intelligence/PlannerEvidenceAdapters.hpp"
#include "strategy/UnitCopyProgress.hpp"

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <limits>
#include <optional>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

namespace tft::composition_intelligence {

enum class UnitIntent { Keep, Seek, Upgrade, Replace, Hold, SellCandidate };
enum class UnitPriorityTier { Carry, TraitCompletion, Core, Composition, Bridge, TemporarySupport, OutsideTarget };
enum class UnitStrategicRelation { ActiveCore, ActiveFlex, SharedCore, SharedFlex, Bridge, OutsideTarget, MissingTarget };
enum class UnitReasonCode {
    RequiredByActiveComposition, CorePriority, BoardContribution, SynergyContribution,
    UpgradeProgress, TargetUnitMissing, BridgeDuringTransition, EquippedItemRisk,
    NotInActiveTarget, InsufficientEvidence, InvestmentIsNotStrategicValue,
    CompositionSnapshotStale, NoActiveComposition, TraitCompletionPriority,
    TemporarySupportJustification
};

struct UnitPriorityReason {
    UnitReasonCode code{UnitReasonCode::InsufficientEvidence};
    std::string message;
};

// Returns additional physical progress beyond the strongest owned instance.
// A 2-star target needs two additional 1-star copies. A 3-star target needs two
// additional 2-star instances; only complete groups of three 1-star copies
// can form those instances. Partial mixed-tier groups are not upgrade progress.
inline std::int32_t copy_progress_toward_next_star(
    const std::array<std::int32_t, 4>& copies_by_star,
    std::int32_t highest_star,
    std::int32_t affordable_shop_copies = 0) noexcept {
    return strategy::copies_toward_next_star(
        copies_by_star, highest_star, affordable_shop_copies);
}

// Compatibility overload for callers that only have the old aggregate count.
// New runtime integrations must provide physical per-tier counts.
inline std::int32_t copy_progress_toward_next_star(
    std::int32_t copies_owned, std::int32_t highest_star) noexcept {
    if (copies_owned <= 0 || highest_star < 1 || highest_star >= 3) return 0;
    const std::int32_t baseline = highest_star == 1 ? 1 : 3;
    return std::clamp(copies_owned - baseline, 0, highest_star == 1 ? 2 : 6);
}

struct UnitPriorityEvidence {
    std::int32_t champion_id{-1};
    double board_contribution{0.5}; // normalized [0,1], supplied by caller
    double synergy_contribution{0.5}; // normalized [0,1], supplied by caller
    double confidence{0.5}; // evidence confidence, not a calibrated probability
    std::int32_t copies_toward_next_star{0};
    std::int32_t copies_in_shop{0};
    std::int32_t unit_cost{-1}; // -1 means unknown; never infer affordability.
    bool trait_completion{false};
    // Pool availability is separate from owned/shop copies. -1 means unknown.
    std::int32_t pool_remaining{-1};
    // Appended availability flags preserve legacy aggregate initialization.
    bool board_contribution_available{true};
    bool synergy_contribution_available{true};
};

struct UnitPriorityOwnedUnit {
    std::int32_t champion_id{-1};
    std::int32_t copies{0};
    std::int32_t highest_star{1};
    bool on_board{false};
    std::vector<std::string> equipped_item_ids;
    // Physical instance counts by star tier; index 0 is intentionally unused.
    // This prevents mixed 1★/2★ copies from being flattened into false progress.
    std::array<std::int32_t, 4> copies_by_star{};
    // Exact row-major 4x7 board slots occupied by this champion's physical copies.
    std::vector<std::int32_t> board_slots;
};

struct UnitPriorityTemporarySupport {
    std::int32_t champion_id{-1};
    std::string reason;
    double confidence{0.0};
};

struct UnitPriorityContext {
    std::string composition_id;
    std::uint64_t composition_version{0};
    std::optional<CompositionTransitionPlan> transition;
    std::vector<UnitPriorityOwnedUnit> owned_units; // board + bench, aggregated per champion
    std::vector<UnitPriorityEvidence> evidence;
    const PlannerEvidenceSnapshot* planner_evidence{nullptr};
    std::uint64_t match_id{0};
    std::int32_t player_id{-1};
    std::uint32_t round{0};
    std::int32_t gold_available{-1}; // -1 means unavailable/unknown.
    // Appended to preserve positional aggregate initialization in existing consumers.
    std::vector<UnitPriorityTemporarySupport> temporary_support;
    // Exact native decision sequence for strict planner-evidence joins.
    std::uint64_t sequence{0};
    // Expensive/optional board-slot detail is copied only for explicit audit capture.
    bool include_audit_positions{false};
};

struct UnitPriorityConfig {
    double minimum_evidence_confidence{0.25};
    double keep_contribution_threshold{0.35};
    double upgrade_contribution_threshold{0.25};
    std::int32_t copies_to_next_star_threshold{2};
};

struct UnitPriority {
    std::int32_t champion_id{-1};
    UnitIntent intent{UnitIntent::Hold};
    UnitStrategicRelation relation{UnitStrategicRelation::OutsideTarget};
    std::int32_t copies_owned{0};
    std::int32_t highest_star{1};
    std::int32_t target_star{0}; // 0 means no upgrade target
    bool on_board{false};
    bool sale_restricted{false};
    std::int32_t priority{0}; // larger means more strategically urgent
    double confidence{0.0}; // explicitly not a probability
    double board_contribution{0.0};
    double synergy_contribution{0.0};
    std::vector<UnitPriorityReason> reasons;
    // Appended to preserve positional aggregate initialization in existing consumers.
    UnitPriorityTier tier{UnitPriorityTier::OutsideTarget};
    // Canonical upgrade evidence; physical counts never include shop or pool.
    std::array<std::int32_t, 4> copies_by_star{};
    std::int32_t copies_in_shop{0};
    std::int32_t affordable_shop_copies{0};
    std::int32_t copies_toward_next_star{0};
    std::int32_t copies_needed_for_next_star{0};
    std::int32_t pool_remaining{-1};
    bool pool_known{false};
    bool target_unit{false};
    bool has_pair{false};
    std::int32_t copies_needed_for_pair{0};
    // Board slots are observed state, not inferred from champion identity.
    std::vector<std::int32_t> board_slots;
};

struct UnitPrioritySnapshot {
    std::string composition_id;
    std::uint64_t composition_version{0};
    std::vector<UnitPriority> units; // owned units plus missing target units
    bool stale{false};
    std::string stale_reason;
    std::vector<std::string> evidence_consumed;
    std::vector<std::string> evidence_rejected;
};

class UnitPriorityPlanner {
public:
    explicit UnitPriorityPlanner(UnitPriorityConfig config = {}) : config_(config) {}

    UnitPrioritySnapshot resolve(
        const std::optional<ActiveComposition>& active,
        const UnitPriorityContext& context) const {
        UnitPrioritySnapshot out;
        if (!active) {
            out.stale = false;
            out.stale_reason.clear();
            return out;
        }
        out.composition_id = active->candidate.composition_id;
        out.composition_version = active->version;
        if (context.composition_id != active->candidate.composition_id ||
            context.composition_version != active->version) {
            out.stale = true;
            out.stale_reason = "context composition identity/version does not match active composition";
            return out;
        }

        const PlannerEvidenceSnapshot* accepted_evidence = nullptr;
        bool board_evidence_valid = false;
        if (context.planner_evidence) {
            const auto& snapshot = *context.planner_evidence;
            if (PlannerEvidenceAdapters::snapshot_identity_matches(snapshot, context.match_id,
                    context.player_id, active->candidate.composition_id, active->version, context.round,
                    context.sequence)) {
                accepted_evidence = &snapshot;
                if (PlannerEvidenceAdapters::source_matches(snapshot.board.metadata, context.round, context.sequence)) {
                    board_evidence_valid = true;
                    out.evidence_consumed.push_back("BoardEvaluation:role_gap_priority_context");
                }
                else out.evidence_rejected.push_back("BoardEvaluation:" + snapshot.board.metadata.reason);
                if (PlannerEvidenceAdapters::source_matches(snapshot.items.metadata, context.round, context.sequence))
                    out.evidence_consumed.push_back("ItemEngine:equipped_item_risk");
                else out.evidence_rejected.push_back("ItemEngine:" + snapshot.items.metadata.reason);
            } else out.evidence_rejected.push_back("PlannerEvidenceSnapshot:identity_mismatch");
        }
        // Strategic intent is keyed by champion identity, never by a physical
        // board/bench instance. Merge repeated rows defensively so a caller that
        // supplies split locations cannot make the last instance overwrite all
        // earlier copy, star, board, or item evidence.
        std::unordered_map<std::int32_t, UnitPriorityOwnedUnit> owned;
        const auto merge_board_slots = [&](UnitPriorityOwnedUnit& target,
                                           const UnitPriorityOwnedUnit& source) {
            if (!context.include_audit_positions) {
                target.board_slots.clear();
                return;
            }
            for (const auto slot : source.board_slots) {
                if (slot < 0 || slot >= 28) {
                    out.evidence_rejected.push_back("UnitPriorityOwnedUnit:invalid_board_slot");
                    continue;
                }
                if (std::find(target.board_slots.begin(), target.board_slots.end(), slot) ==
                    target.board_slots.end()) {
                    target.board_slots.push_back(slot);
                } else {
                    out.evidence_rejected.push_back("UnitPriorityOwnedUnit:duplicate_board_slot");
                }
            }
        };
        for (const auto& unit : context.owned_units) {
            if (unit.champion_id < 0 || unit.copies <= 0) continue;
            auto [entry, inserted] = owned.try_emplace(unit.champion_id, unit);
            if (inserted) {
                entry->second.board_slots.clear();
                merge_board_slots(entry->second, unit);
                continue;
            }
            auto& aggregate = entry->second;
            const auto saturating_add = [](std::int32_t left, std::int32_t right) {
                const auto sum = static_cast<std::int64_t>(std::max(0, left)) +
                    static_cast<std::int64_t>(std::max(0, right));
                return static_cast<std::int32_t>(std::min<std::int64_t>(
                    sum, std::numeric_limits<std::int32_t>::max()));
            };
            aggregate.copies = saturating_add(aggregate.copies, unit.copies);
            aggregate.highest_star = std::max(aggregate.highest_star, unit.highest_star);
            aggregate.on_board = aggregate.on_board || unit.on_board;
            merge_board_slots(aggregate, unit);
            for (std::size_t star = 1; star <= 3; ++star)
                aggregate.copies_by_star[star] = saturating_add(
                    aggregate.copies_by_star[star], unit.copies_by_star[star]);
            for (const auto& item_id : unit.equipped_item_ids) {
                if (!item_id.empty() && std::find(aggregate.equipped_item_ids.begin(),
                        aggregate.equipped_item_ids.end(), item_id) == aggregate.equipped_item_ids.end())
                    aggregate.equipped_item_ids.push_back(item_id);
            }
        }
        std::unordered_map<std::int32_t, const UnitPriorityEvidence*> evidence;
        for (const auto& item : context.evidence)
            if (item.champion_id >= 0) evidence[item.champion_id] = &item;

        std::unordered_set<std::int32_t> emitted;
        for (const auto& target : active->candidate.units) {
            const auto found = owned.find(target.champion_id);
            if (found == owned.end()) {
                const auto* ev = find_evidence(evidence, target.champion_id);
                auto item = missing_target(target, ev);
                item.tier = priority_tier(target, ev);
                item.priority = tier_base(item.tier) + std::clamp(target.priority, 0, 49);
                const auto affordable_shop = affordable_shop_copies(ev, context);
                item.affordable_shop_copies = affordable_shop;
                if (affordable_shop > 0) {
                    item.priority += std::min(15, affordable_shop * 5);
                    item.reasons.push_back({UnitReasonCode::UpgradeProgress,
                        "Oferta na loja contribui para o progresso de evolução desta unidade da composição."});
                }
                if (ev && ev->trait_completion)
                    item.reasons.push_back({UnitReasonCode::TraitCompletionPriority,
                        "Unidade necessária para completar ou ativar trait relevante da composição."});
                item.confidence = 0.35;
                if (board_evidence_valid) {
                    const auto& board = accepted_evidence->board;
                    if (target.role == UnitRole::Frontline && board.missing_frontline_count > 0)
                        item.priority += 15;
                    if (target.role == UnitRole::MainCarry &&
                        (board.missing_backline_count > 0 || board.exposed_carry_count > 0))
                        item.priority += 15;
                }
                item.reasons.push_back({UnitReasonCode::TargetUnitMissing,
                    target.core ? "Core da composição ativa ainda não possuído; procurar a unidade."
                                : "Slot da composição ativa ainda não possuído; procurar quando viável."});
                out.units.push_back(std::move(item));
                emitted.insert(target.champion_id);
                continue;
            }
            const auto* ev = find_evidence(evidence, target.champion_id);
            auto owned_with_items = found->second;
            if (accepted_evidence && PlannerEvidenceAdapters::source_matches(accepted_evidence->items.metadata, context.round, context.sequence)) {
                const auto item_unit = std::find_if(accepted_evidence->items.units.begin(),
                    accepted_evidence->items.units.end(), [&](const auto& item) {
                        return item.champion_id == target.champion_id;
                    });
                if (item_unit != accepted_evidence->items.units.end())
                    owned_with_items.equipped_item_ids = item_unit->equipped_item_ids;
            }
            auto resolved = resolve_owned(target, owned_with_items, ev, context);
            if (board_evidence_valid) {
                const auto& board = accepted_evidence->board;
                if (target.role == UnitRole::Frontline && board.missing_frontline_count > 0)
                    resolved.priority += 15;
                if (target.role == UnitRole::MainCarry &&
                    (board.missing_backline_count > 0 || board.exposed_carry_count > 0))
                    resolved.priority += 15;
            }
            out.units.push_back(std::move(resolved));
            emitted.insert(target.champion_id);
        }

        for (const auto& owned_pair : owned) {
            if (emitted.count(owned_pair.first)) continue;
            const auto* ev = find_evidence(evidence, owned_pair.first);
            auto owned_with_items = owned_pair.second;
            if (accepted_evidence && PlannerEvidenceAdapters::source_matches(accepted_evidence->items.metadata, context.round, context.sequence)) {
                const auto item_unit = std::find_if(accepted_evidence->items.units.begin(), accepted_evidence->items.units.end(), [&](const auto& item) { return item.champion_id == owned_pair.first; });
                if (item_unit != accepted_evidence->items.units.end()) owned_with_items.equipped_item_ids = item_unit->equipped_item_ids;
            }
            out.units.push_back(resolve_outside_target(owned_pair.first, owned_with_items, ev, context));
        }
        std::sort(out.units.begin(), out.units.end(), [](const auto& a, const auto& b) {
            if (a.priority != b.priority) return a.priority > b.priority;
            return a.champion_id < b.champion_id;
        });
        return out;
    }

private:
    static std::int32_t affordable_shop_copies(
        const UnitPriorityEvidence* ev, const UnitPriorityContext& context) {
        if (!ev || ev->unit_cost <= 0 || context.gold_available < 0) return 0;
        const auto affordable = context.gold_available / ev->unit_cost;
        return std::clamp(ev->copies_in_shop, 0, affordable);
    }
    static std::int32_t tier_base(UnitPriorityTier tier) {
        switch (tier) {
            case UnitPriorityTier::Carry: return 500;
            case UnitPriorityTier::Core: return 400;
            case UnitPriorityTier::TraitCompletion: return 300;
            case UnitPriorityTier::Composition: return 200;
            case UnitPriorityTier::Bridge: return 150;
            case UnitPriorityTier::TemporarySupport: return 100;
            case UnitPriorityTier::OutsideTarget: return 0;
        }
        return 0;
    }
    static UnitPriorityTier priority_tier(const CompositionUnit& target,
                                          const UnitPriorityEvidence* ev) {
        if (target.role == UnitRole::MainCarry || target.role == UnitRole::SecondaryCarry)
            return UnitPriorityTier::Carry;
        if (target.core) return UnitPriorityTier::Core;
        if (ev && ev->trait_completion) return UnitPriorityTier::TraitCompletion;
        return UnitPriorityTier::Composition;
    }
    static const UnitPriorityTemporarySupport* find_temporary_support(
        const UnitPriorityContext& context, std::int32_t id) {
        const auto it = std::find_if(context.temporary_support.begin(), context.temporary_support.end(),
            [&](const auto& item) { return item.champion_id == id && !item.reason.empty() &&
                std::isfinite(item.confidence) && item.confidence >= 0.25; });
        return it == context.temporary_support.end() ? nullptr : &*it;
    }
    static double clamp01(double v) {
        return std::isfinite(v) ? std::clamp(v, 0.0, 1.0) : 0.0;
    }
    static const UnitPriorityEvidence* find_evidence(
        const std::unordered_map<std::int32_t, const UnitPriorityEvidence*>& map,
        std::int32_t id) {
        const auto it = map.find(id);
        return it == map.end() ? nullptr : it->second;
    }
    static bool contains(const std::vector<std::int32_t>& ids, std::int32_t id) {
        return std::find(ids.begin(), ids.end(), id) != ids.end();
    }
    static UnitStrategicRelation relation(
        const CompositionUnit& unit, const UnitPriorityContext& context) {
        const bool shared = context.transition &&
            contains(context.transition->shared_unit_ids, unit.champion_id);
        if (shared)
            return unit.core ? UnitStrategicRelation::SharedCore : UnitStrategicRelation::SharedFlex;
        return unit.core ? UnitStrategicRelation::ActiveCore : UnitStrategicRelation::ActiveFlex;
    }
    static UnitPriority missing_target(const CompositionUnit& target,
                                       const UnitPriorityEvidence* ev) {
        UnitPriority out;
        out.champion_id = target.champion_id;
        out.intent = UnitIntent::Seek;
        out.relation = UnitStrategicRelation::MissingTarget;
        out.target_unit = true;
        out.copies_needed_for_pair = 2;
        if (ev) {
            out.copies_in_shop = std::max(0, ev->copies_in_shop);
            out.pool_known = ev->pool_remaining >= 0;
            out.pool_remaining = out.pool_known ? ev->pool_remaining : -1;
        }
        out.reasons.push_back({UnitReasonCode::TargetUnitMissing, "Unidade prevista na composição, mas ainda não possuída."});
        return out;
    }
    UnitPriority resolve_owned(
        const CompositionUnit& target, const UnitPriorityOwnedUnit& owned,
        const UnitPriorityEvidence* ev, const UnitPriorityContext& context) const {
        UnitPriority out;
        out.champion_id = target.champion_id;
        out.tier = priority_tier(target, ev);
        out.relation = relation(target, context);
        out.copies_owned = owned.copies;
        out.highest_star = std::clamp(owned.highest_star, 1, 3);
        out.on_board = owned.on_board;
        out.target_unit = true;
        out.copies_by_star = owned.copies_by_star;
        if (context.include_audit_positions) out.board_slots = owned.board_slots;
        out.copies_in_shop = ev ? std::max(0, ev->copies_in_shop) : 0;
        out.pool_known = ev && ev->pool_remaining >= 0;
        out.pool_remaining = out.pool_known ? ev->pool_remaining : -1;
        out.board_contribution = ev && ev->board_contribution_available
            ? clamp01(ev->board_contribution) : 0.0;
        out.synergy_contribution = ev && ev->synergy_contribution_available
            ? clamp01(ev->synergy_contribution) : 0.0;
        out.confidence = ev ? clamp01(ev->confidence) : 0.25;
        out.priority = tier_base(out.tier) + std::clamp(target.priority, 0, 49);
        out.reasons.push_back({UnitReasonCode::RequiredByActiveComposition,
            target.core ? "Unidade core da composição ativa." : "Unidade prevista na composição ativa."});
        if (target.core)
            out.reasons.push_back({UnitReasonCode::CorePriority, "A composição marca esta unidade como core."});
        if (ev && ev->board_contribution_available &&
            out.board_contribution >= config_.keep_contribution_threshold)
            out.reasons.push_back({UnitReasonCode::BoardContribution, "Contribuição observada no board acima do limite configurado."});
        if (ev && ev->synergy_contribution_available &&
            out.synergy_contribution >= config_.keep_contribution_threshold)
            out.reasons.push_back({UnitReasonCode::SynergyContribution, "Contribuição observada para sinergias acima do limite configurado."});

        const auto affordable_shop = affordable_shop_copies(ev, context);
        const bool has_physical_tier_counts =
            std::any_of(owned.copies_by_star.begin() + 1, owned.copies_by_star.end(),
                [](std::int32_t count) { return count > 0; });
        const auto copies_to_upgrade = has_physical_tier_counts
            ? copy_progress_toward_next_star(
                owned.copies_by_star, out.highest_star, affordable_shop)
            : (ev ? std::max(0, ev->copies_toward_next_star) + affordable_shop : 0);
        out.affordable_shop_copies = affordable_shop;
        out.copies_toward_next_star = copies_to_upgrade;
        out.copies_needed_for_next_star = out.highest_star < 3
            ? std::max(0, 2 - copies_to_upgrade) : 0;
        const auto owned_upgrade_progress = has_physical_tier_counts
            ? copy_progress_toward_next_star(owned.copies_by_star, out.highest_star, 0)
            : (ev ? std::max(0, ev->copies_toward_next_star) : 0);
        out.has_pair = out.highest_star < 3 && owned_upgrade_progress >= 1;
        out.copies_needed_for_pair = out.highest_star < 3 && !out.has_pair ? 1 : 0;
        if (ev && ev->trait_completion)
            out.reasons.push_back({UnitReasonCode::TraitCompletionPriority,
                "Unidade completa ou ativa trait relevante da composição; prioridade acima das demais peças flexíveis."});
        if (out.confidence < config_.minimum_evidence_confidence && !target.core &&
            target.role != UnitRole::MainCarry && target.role != UnitRole::SecondaryCarry &&
            !(ev && ev->trait_completion)) {
            out.intent = UnitIntent::Hold;
            out.priority = std::max(0, target.priority);
            out.reasons.push_back({UnitReasonCode::InsufficientEvidence, "Evidência insuficiente para promover upgrade ou substituição; manter em observação."});
        } else if (out.highest_star < 3 &&
                   copies_to_upgrade >= std::max(1, config_.copies_to_next_star_threshold) &&
                   ((ev && ev->board_contribution_available &&
                     out.board_contribution >= config_.upgrade_contribution_threshold) || target.core ||
                    target.role == UnitRole::MainCarry || target.role == UnitRole::SecondaryCarry ||
                    (ev && ev->trait_completion))) {
            out.intent = UnitIntent::Upgrade;
            out.target_star = out.highest_star < 2 ? 2 : out.highest_star + 1;
            out.priority += 20;
            out.reasons.push_back({UnitReasonCode::UpgradeProgress, "Há cópias em progresso para o próximo nível de estrelas e contribuição suficiente."});
        } else {
            out.intent = UnitIntent::Keep;
            out.reasons.push_back({UnitReasonCode::InvestmentIsNotStrategicValue,
                "A posse/investimento foi registrado, mas a decisão KEEP decorre do papel na composição ativa, não do custo passado."});
        }
        if (!owned.equipped_item_ids.empty()) {
            out.sale_restricted = true;
            out.reasons.push_back({UnitReasonCode::EquippedItemRisk, "Unidade possui itens equipados; qualquer substituição/venda exige avaliação explícita do risco dos itens."});
        }
        (void)context;
        return out;
    }

    UnitPriority resolve_outside_target(
        std::int32_t id, const UnitPriorityOwnedUnit& owned,
        const UnitPriorityEvidence* ev, const UnitPriorityContext& context) const {
        UnitPriority out;
        out.champion_id = id;
        out.copies_owned = owned.copies;
        out.highest_star = std::clamp(owned.highest_star, 1, 3);
        out.on_board = owned.on_board;
        out.copies_by_star = owned.copies_by_star;
        if (context.include_audit_positions) out.board_slots = owned.board_slots;
        out.copies_in_shop = ev ? std::max(0, ev->copies_in_shop) : 0;
        out.pool_known = ev && ev->pool_remaining >= 0;
        out.pool_remaining = out.pool_known ? ev->pool_remaining : -1;
        out.affordable_shop_copies = affordable_shop_copies(ev, context);
        out.copies_toward_next_star = copy_progress_toward_next_star(
            owned.copies_by_star, out.highest_star, out.affordable_shop_copies);
        out.copies_needed_for_next_star = out.highest_star < 3
            ? std::max(0, 2 - out.copies_toward_next_star) : 0;
        const auto owned_upgrade_progress = copy_progress_toward_next_star(
            owned.copies_by_star, out.highest_star, 0);
        out.has_pair = out.highest_star < 3 && owned_upgrade_progress >= 1;
        out.copies_needed_for_pair = out.highest_star < 3 && !out.has_pair ? 1 : 0;
        out.board_contribution = ev && ev->board_contribution_available
            ? clamp01(ev->board_contribution) : 0.0;
        out.synergy_contribution = ev && ev->synergy_contribution_available
            ? clamp01(ev->synergy_contribution) : 0.0;
        out.confidence = ev ? clamp01(ev->confidence) : 0.2;
        out.priority = 0;
        const auto* transition = context.transition ? &*context.transition : nullptr;
        out.tier = UnitPriorityTier::OutsideTarget;
        if (transition && contains(transition->bridge_unit_ids, id)) {
            out.tier = UnitPriorityTier::Bridge;
            out.intent = UnitIntent::Hold;
            out.relation = UnitStrategicRelation::Bridge;
            out.priority = tier_base(out.tier);
            out.reasons.push_back({UnitReasonCode::BridgeDuringTransition, "Unidade fora do alvo final, mas identificada como ponte na transição ativa."});
        } else if (const auto* temporary = find_temporary_support(context, id)) {
            out.intent = UnitIntent::Hold;
            out.relation = UnitStrategicRelation::OutsideTarget;
            out.tier = UnitPriorityTier::TemporarySupport;
            out.priority = tier_base(out.tier);
            out.confidence = clamp01(temporary->confidence);
            out.reasons.push_back({UnitReasonCode::TemporarySupportJustification,
                "Retenção temporária explicitamente justificada: " + temporary->reason});
        } else if (!owned.equipped_item_ids.empty() ||
                   (transition && contains(transition->item_risk_unit_ids, id))) {
            out.intent = UnitIntent::Hold;
            out.relation = UnitStrategicRelation::OutsideTarget;
            out.sale_restricted = true;
            out.priority = 10;
            out.reasons.push_back({UnitReasonCode::EquippedItemRisk, "Risco de itens impede recomendar venda sem avaliação adicional."});
        } else if (owned.copies >= 2 || out.highest_star > 1) {
            out.intent = UnitIntent::Hold;
            out.relation = UnitStrategicRelation::OutsideTarget;
            out.sale_restricted = true;
            out.priority = 15;
            out.reasons.push_back({UnitReasonCode::UpgradeProgress,
                "Unidade possui par ou nível de estrelas concluído; preservar até avaliar explicitamente o custo de quebrar esse progresso."});
        } else if (transition && contains(transition->sell_candidate_unit_ids, id)) {
            if (!ev || out.confidence < config_.minimum_evidence_confidence) {
                out.intent = UnitIntent::Hold;
                out.relation = UnitStrategicRelation::OutsideTarget;
                out.priority = 10;
                out.reasons.push_back({UnitReasonCode::InsufficientEvidence,
                    "Evidência insuficiente para confirmar que a unidade fora do alvo é dispensável; não recomendar venda."});
            } else {
                out.intent = UnitIntent::SellCandidate;
                out.relation = UnitStrategicRelation::OutsideTarget;
                out.priority = 5;
                out.reasons.push_back({UnitReasonCode::NotInActiveTarget, "Transição classificou a unidade como candidata à venda; nenhuma ação é executada."});
            }
        } else {
            out.intent = UnitIntent::Replace;
            out.relation = UnitStrategicRelation::OutsideTarget;
            out.priority = 0;
            out.reasons.push_back({UnitReasonCode::NotInActiveTarget, "Unidade não pertence à composição ativa e não foi identificada como bridge."});
        }
        if (owned.copies > 0)
            out.reasons.push_back({UnitReasonCode::InvestmentIsNotStrategicValue, "Cópias e investimento passado não são, isoladamente, motivo para KEEP."});
        return out;
    }

    UnitPriorityConfig config_;
};

} // namespace tft::composition_intelligence
