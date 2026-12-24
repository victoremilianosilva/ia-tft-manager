
#include "lobby/TraitMilestones.hpp"
#include "counterfactual/RandomEngineState.hpp"
#include "lobby/TftEngine.hpp"

#include <algorithm>
#include <cmath>
#include <chrono>
#include <cstdint>
#include <deque>
#include <exception>
#include <fstream>
#include <filesystem>
#include <functional>
#include <iterator>
#include <map>
#include <limits>
#include <unordered_map>
#include <unordered_set>
#include <nlohmann/json.hpp>
#include <memory>
#include <optional>
#include <random>
#include <set>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

#include "lobby/ChampionCatalog.hpp"
#include "lobby/SemanticSha256.hpp"
#include "composition_intelligence/CompositionSourceAdapters.hpp"
#include "composition_intelligence/StrategicContextBridge.hpp"
#include "lobby/UnitInstanceFactory.hpp"
#include "lobby/UnitPool.hpp"
#include "lobby/EconomyEngine.hpp"
#include "combat/CombatEngine.hpp"
#include "combat/CombatTraitCatalog.hpp"
#include "combat/CombatEvidence.hpp"
#include "combat/CombatProjectionEngine.hpp"
#include "lobby/ShopEngine.hpp"
#include "strategy/SynergyCounter.hpp"
#include "strategy/PositioningEngine.hpp"
#include "strategy/BoardEvaluation.hpp"
#include "strategy/UnitCombatClassifier.hpp"
#include "strategy/UnitCopyProgress.hpp"
#include "reward/RewardModel.hpp"
#include "reward/RewardManager.hpp"
#include "strategy/NativeStrategicCompositionGenerator.hpp"
#include "strategy/StrategicEvidenceContext.hpp"
#include "strategy/StrategicPlanner.hpp"
#include "strategy/EconomicController.hpp"
#include "strategy/UnifiedStrategicRuntime.hpp"

#include "decision/ActionMaskEngine.hpp"
#include "decision/DecisionState.hpp"
#include "decision/AntiLoopEngine.hpp"
#include "decision/MoveValidator.hpp"
#include "decision/DecisionTypes.hpp"
#include "items/ItemCatalog.hpp"
#include "items/ItemEngine.hpp"
#include "items/PveLootDistribution.hpp"
#include "items/CombatItemAdapter.hpp"
#include "composition_intelligence/CompositionDiagnostics.hpp"
#include "composition_intelligence/ContextualActionEvaluator.hpp"
#include "composition_intelligence/StrategicActionExecutor.hpp"
#include "composition_intelligence/StrategicActionCandidateBuilder.hpp"
#include "composition_intelligence/StrategicPositionPlanner.hpp"
#include "composition_intelligence/CompositionIntelligenceRuntime.hpp"
#include "composition_intelligence/ShadowFailureBoundary.hpp"

#include <cstdlib>

#ifndef TFT_DEFAULT_ITEM_CATALOG_PATH
#define TFT_DEFAULT_ITEM_CATALOG_PATH "data/itens.json"
#endif

#ifndef TFT_DEFAULT_TRAIT_COMBAT_CATALOG_PATH
#define TFT_DEFAULT_TRAIT_COMBAT_CATALOG_PATH "data/trait_combat_effects.json"
#endif

#ifndef TFT_COMP_DIRECTION_MIN_RELATIVE_ADVANTAGE
#define TFT_COMP_DIRECTION_MIN_RELATIVE_ADVANTAGE 0.20
#endif
#ifndef TFT_COMP_DIRECTION_MIN_ABSOLUTE_ADVANTAGE
#define TFT_COMP_DIRECTION_MIN_ABSOLUTE_ADVANTAGE 0.75
#endif
#ifndef TFT_COMP_DIRECTION_REQUIRED_UPDATES
#define TFT_COMP_DIRECTION_REQUIRED_UPDATES 3
#endif

#ifndef TFT_DEFAULT_CATALOG_PATH
#define TFT_DEFAULT_CATALOG_PATH "data/units_gerado.json"
#endif

namespace tft {

namespace {

constexpr std::uint32_t kRoundsPerStage = 7;
// Semantic entity/action-head feature widths remain part of the native snapshot
// contract; they are not offsets in the neutral PPO observation carrier.
constexpr std::size_t kCandidateFeatureDim = 6;
constexpr std::size_t kAnvilOptionCount = 9;
constexpr std::size_t kAnvilOptionFeatureDim = 11;
constexpr std::size_t kItemSemanticFeatureDim = 17;
constexpr std::size_t kItemTargetFeatureDim = 17;
constexpr std::uint32_t kActionMemoryHorizon = 10;

std::int32_t stage_damage(std::uint32_t stage) noexcept {
    switch (stage) {
        case 1: return 0;
        case 2: return 2;
        case 3: return 6;
        case 4: return 7;
        case 5: return 10;
        case 6: return 12;
        case 7: return 17;
        default: return 17;
    }
}

// Internal round index follows TFT's actual 1-based round sequence:
 // 1-1..1-4 are opening/PvE; each following stage has seven rounds.
std::uint32_t stage_for_round(std::uint32_t round_number) noexcept {
    if (round_number <= 4) return 1;
    return 2 + (round_number - 5) / 7;
}

bool is_pvp_round(std::uint32_t round_number) noexcept {
    if (round_number <= 4) return false;
    const auto round_in_stage = ((round_number - 5) % 7) + 1;
    return round_in_stage != 4 && round_in_stage != 7;
}

std::int32_t star_copies(std::int32_t star) noexcept {
    switch (star) {
        case 2: return 3;
        case 3: return 9;
        default: return 1;
    }
}

std::uint64_t matchup_key(std::size_t a, std::size_t b) noexcept {
    const auto low = static_cast<std::uint32_t>(std::min(a, b));
    const auto high = static_cast<std::uint32_t>(std::max(a, b));
    return (static_cast<std::uint64_t>(low) << 32U) | high;
}

// Máscaras provisórias utilizadas como fallback.
PlayerActionMasks make_default_masks() {
    PlayerActionMasks masks{};

    masks.type_mask[6] = 1;
    masks.shop_mask[0] = 1;
    masks.bench_source_mask[0] = 1;
    masks.board_target_mask[0] = 1;
    masks.board_source_mask[0] = 1;
    masks.bench_move_source_mask[0] = 1;
    masks.board_move_target_masks[0] = 1;
    masks.bench_to_board_target_masks[0] = 1;

    return masks;
}

// Shared native role classifier for the identity-bound semantic item-target projection.
std::int32_t native_observation_role(
    const UnitInstance& unit, const ChampionDefinition& def
) {
    tft::strategy::UnitCombatSignals signals;
    signals.base_role = def.combat_profile.role;
    signals.attack_range = def.stats.attack_range > 0.0
        ? def.stats.attack_range : def.combat_profile.attack_range;
    signals.max_health = def.stats.max_hp;
    signals.armor = def.stats.armor;
    signals.magic_resist = def.stats.magic_resist;
    signals.attack_damage = def.stats.attack_damage;
    signals.attack_speed = def.stats.attack_speed;
    signals.ability_text = def.ability.description + " " + def.ability.name;
    for (const auto& item : unit.items) {
        signals.item_health += item.health;
        signals.item_armor += item.armor;
        signals.item_magic_resist += item.magic_resist;
        signals.item_attack_damage += item.attack_damage;
        signals.item_attack_speed += item.attack_speed;
        signals.item_ability_power += item.ability_power;
        signals.item_crit += item.critical_strike_chance;
    }
    return tft::strategy::UnitCombatClassifier::classify(signals).positioning_role;
}

std::array<float, kItemSemanticFeatureDim> encode_item_semantic_features(
    const items::ItemDefinition& item
) {
    return {
        static_cast<float>(std::clamp(item.attack_damage / 100.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.attack_speed / 2.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.ability_power / 100.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.critical_strike_chance, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.critical_strike_damage / 2.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.max_health / 2000.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.armor / 100.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.magic_resist / 100.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.omnivamp, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.damage_amplification, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.damage_reduction, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.mana / 100.0, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.carry_weight, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.tank_weight, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.support_weight, 0.0, 1.0)),
        static_cast<float>(std::clamp(item.utility_weight, 0.0, 1.0)),
        item.grants_trait.empty() ? 0.0f : 1.0f
    };
}

double unit_composition_score(
    const composition_intelligence::UnitPrioritySnapshot& priorities,
    std::int32_t champion_id, std::int32_t star
) {
    // Native reward adapter over the canonical UnitPriorityPlanner output.
    if (priorities.stale || priorities.units.empty()) return 0.0;
    const auto found = std::find_if(priorities.units.begin(), priorities.units.end(),
        [&](const auto& unit) { return unit.champion_id == champion_id; });
    if (found == priorities.units.end()) return -1.2;
    double score = static_cast<double>(std::max(0, found->priority)) / 30.0;
    if (found->intent == composition_intelligence::UnitIntent::Upgrade)
        score += 1.5;
    score += std::clamp(star - 1, 0, 2) * 0.25;
    return std::clamp(score, -1.2, 18.0);
}

std::string generate_engine_instance_id() {
    // Random per native Engine object; never derived from seed or episode.
    std::random_device source;
    std::array<std::uint8_t, 16> bytes{};
    for (auto& byte : bytes) {
        byte = static_cast<std::uint8_t>(source() & 0xffu);
    }
    bytes[6] = static_cast<std::uint8_t>((bytes[6] & 0x0fu) | 0x40u);
    bytes[8] = static_cast<std::uint8_t>((bytes[8] & 0x3fu) | 0x80u);
    constexpr char hex[] = "0123456789abcdef";
    std::string result;
    result.reserve(36);
    for (std::size_t i = 0; i < bytes.size(); ++i) {
        if (i == 4 || i == 6 || i == 8 || i == 10) result.push_back('-');
        result.push_back(hex[(bytes[i] >> 4) & 0x0f]);
        result.push_back(hex[bytes[i] & 0x0f]);
    }
    return result;
}

} // namespace

// ============================================================
// IMPLEMENTAÇÃO INTERNA
// ============================================================

using CompositionIntelligencePlayerState =
    tft::composition_intelligence::CompositionIntelligencePlayerRuntime;

struct TFTEngine::Impl {
    StrategicProfileCaptureMetrics strategic_profile_capture_metrics{};
    bool strategic_profile_metrics_enabled{false};
    struct PlayerTransition {
        float action_reward{0.0f};
        bool acted{false};
        bool action_succeeded{false};
        bool board_capacity_violation{false};
        std::int32_t action_cost{0};
        std::int32_t sale_proceeds{0};
        std::int32_t gold_before_action{0};
        std::int32_t gold_after_action{0};
        std::int32_t interest_before_action{0};
        std::int32_t interest_after_action{0};
        std::int32_t level_before_action{0};
        std::int32_t level_after_action{0};
        std::int32_t xp_before_action{0};
        std::int32_t xp_after_action{0};
        bool auto_merge{false};
        bool board_quality_evidence_available{false};
        double board_quality_score_before{0.0};
        double board_quality_score_after{0.0};
        double board_quality_shadow_reward{0.0};
        std::int32_t board_quality_action_cost{0};
        std::uint32_t board_quality_stage{0};
        bool economic_reward_evidence_available{false};
        double economic_reward{0.0};
        double economic_interest_reward{0.0};
        double economic_xp_reward{0.0};
        double economic_shop_opportunity_reward{0.0};
        std::int32_t economic_interest_before{0};
        std::int32_t economic_interest_after{0};
        double economic_xp_progress_before{0.0};
        double economic_xp_progress_after{0.0};
        std::int32_t economic_xp_to_next_before{0};
        std::int32_t economic_xp_to_next_after{0};
        double economic_shop_opportunity_before{0.0};
        double economic_shop_opportunity_after{0.0};
        double economic_capacity_pressure{0.0};
        std::int32_t economic_board_count_before{0};
        std::int32_t economic_level_before{2};
        bool economic_bench_reserve_available{false};
        double economic_hp_before{100.0};
        std::int32_t economic_win_streak_before{0};
        std::int32_t economic_loss_streak_before{0};
        double economic_health_pressure{1.0};
        std::uint32_t economic_stage{0};
        std::vector<std::string> affected_unit_uuids;
        std::string status_reason;
        bool opportunity_cost_evidence_available{false};
        std::int32_t opportunity_selected_champion_id{-1};
        std::int32_t opportunity_selected_shop_slot{-1};
        std::int32_t opportunity_forgone_champion_id{-1};
        std::int32_t opportunity_forgone_shop_slot{-1};
        std::int32_t opportunity_alternatives_considered{0};
        double opportunity_selected_value{0.0};
        double opportunity_forgone_value{0.0};
        double opportunity_margin{0.0};
        double opportunity_cost_reward{0.0};
        bool acquisition_reward_evidence_available{false};
        std::int32_t acquisition_champion_id{-1};
        std::int32_t acquisition_shop_slot{-1};
        double acquisition_selected_copy_value{0.0};
        double acquisition_composition_fit{0.0};
        double acquisition_intent_fit{0.0};
        double acquisition_board_contribution{0.0};
        double acquisition_synergy_contribution{0.0};
        double acquisition_effective_value{0.0};
        double acquisition_reward{0.0};
        bool unit_progression_evidence_available{false};
        std::int32_t unit_progression_champion_id{-1};
        std::array<std::int32_t, 4> unit_progression_copies_before{};
        std::array<std::int32_t, 4> unit_progression_copies_after{};
        double unit_progression_progress_before{0.0};
        double unit_progression_progress_after{0.0};
        double unit_progression_progress_delta{0.0};
        bool unit_progression_pair_formed{false};
        bool unit_progression_pair_broken{false};
        bool unit_progression_upgrade_completed{false};
        bool unit_progression_upgraded_unit_removed{false};
        bool unit_progression_sale_restricted{false};
        bool unit_progression_bench_capacity_relieved{false};
        double unit_progression_sale_context_multiplier{1.0};
        double unit_progression_reward{0.0};
        std::int32_t acquisition_unit_relation{-1};
        bool purchase_rolled_back{false};
        std::int32_t purchase_attempted_cost{0};
        std::int32_t purchase_refund{0};
    };

    struct PlayerEnv {
        // Estado e serviços pertencentes exclusivamente a um jogador.
        std::unique_ptr<ShopEngine> shop;
        std::unique_ptr<items::ItemEngine> item_engine;
        items::Set18ComponentPool pve_component_pool;
        std::array<std::optional<UnitInstance>, kBenchSlots> bench{};
        std::array<std::optional<UnitInstance>, kBoardSlots> board{};
        // Temporal context for the feed-forward policy: actions left this round
        // and age (in actions) of the unit occupying each board slot.
        std::array<std::uint32_t, kBoardSlots> board_move_age{};
        std::uint32_t actions_taken_this_round{0};
        decision::AntiLoopEngine anti_loop;
        PlayerInfo info{};
        PlayerActionMasks action_masks{};
        std::uint64_t mask_generation{0};
        struct MovePreflight {
            std::array<std::int32_t, 6> action{};
            std::uint64_t mask_generation{0};
            bool allowed{false};
            bool capacity_violation{false};
            std::string block_reason;
            bool valid{false};
        } move_preflight{};
        AntiLoopMetrics anti_loop_metrics{};
        PlayerEconomy economy{};

        double previous_board_power{0.0};
        double previous_synergy_score{0.0};
        double previous_positioning_score{0.0};
        std::vector<std::string> strategic_coherence_pending_traits;
        std::uint32_t strategic_coherence_pending_failures{0};
        std::uint64_t strategic_coherence_episode_id{0};
        std::int32_t previous_reward_level{1};
        double last_combat_reward{0.0};
        double round_reward_total{0.0};
        double total_reward{0.0};
        bool placement_reward_given{false};
        // Consecutive successful board movements are shaped as a telescoping
        // potential delta. Reset at every round boundary and non-movement action.
        std::uint32_t movement_sequence_length{0};
        std::uint32_t movement_sequence_round{0};
        bool movement_sequence_round_initialized{false};
        struct ActionEfficiencyHistoryEntry {
            std::string signature;
            bool no_effect{false};
            std::string reason;
        };
        std::deque<ActionEfficiencyHistoryEntry> action_efficiency_history;

        struct ItemActionAudit {
            std::string kind;
            std::string item_id;
            std::string first_component;
            std::string second_component;
            std::string target_uuid;
            std::int32_t target_slot{-1};
            bool target_on_board{false};
            double fit{0.0};
            double immediate_strength{0.0};
            double composition_fit{0.0};
            double role_alignment{0.0};
            double assignment_reward{0.0};
            bool assignment_evidence_available{false};
        };
        ItemActionAudit last_item_action{};

        // Full per-player mutable state at a decision boundary. Catalogs and
        // shared lobby owners are deliberately captured by the lobby envelope.
        struct Snapshot {
            static constexpr std::uint32_t kVersion = 1;
            std::uint32_t version{kVersion};
            std::optional<ShopEngine::Snapshot> shop;
            std::optional<items::ItemEngine::Snapshot> item_engine;
            items::Set18ComponentPool::Snapshot pve_component_pool;
            std::array<std::optional<UnitInstance>, kBenchSlots> bench{};
            std::array<std::optional<UnitInstance>, kBoardSlots> board{};
            std::array<std::uint32_t, kBoardSlots> board_move_age{};
            std::uint32_t actions_taken_this_round{0};
            decision::AntiLoopEngine::Snapshot anti_loop;
            PlayerInfo info{};
            PlayerActionMasks action_masks{};
            std::uint64_t mask_generation{0};
            MovePreflight move_preflight{};
            AntiLoopMetrics anti_loop_metrics{};
            PlayerEconomy economy{};
            double previous_board_power{0.0};
            double previous_synergy_score{0.0};
            double previous_positioning_score{0.0};
            std::vector<std::string> strategic_coherence_pending_traits;
            std::uint32_t strategic_coherence_pending_failures{0};
            std::uint64_t strategic_coherence_episode_id{0};
            std::int32_t previous_reward_level{1};
            double last_combat_reward{0.0};
            double round_reward_total{0.0};
            double total_reward{0.0};
            bool placement_reward_given{false};
            std::uint32_t movement_sequence_length{0};
            std::uint32_t movement_sequence_round{0};
            bool movement_sequence_round_initialized{false};
            std::deque<ActionEfficiencyHistoryEntry> action_efficiency_history;
            ItemActionAudit last_item_action{};
        };

        [[nodiscard]] Snapshot capture_snapshot() const {
            Snapshot snapshot;
            if (shop) snapshot.shop = shop->capture_snapshot();
            if (item_engine) snapshot.item_engine = item_engine->capture_snapshot();
            snapshot.pve_component_pool = pve_component_pool.capture_snapshot();
            snapshot.bench = bench;
            snapshot.board = board;
            snapshot.board_move_age = board_move_age;
            snapshot.actions_taken_this_round = actions_taken_this_round;
            snapshot.anti_loop = anti_loop.capture_snapshot();
            snapshot.info = info;
            snapshot.action_masks = action_masks;
            snapshot.mask_generation = mask_generation;
            snapshot.move_preflight = move_preflight;
            snapshot.anti_loop_metrics = anti_loop_metrics;
            snapshot.economy = economy;
            snapshot.previous_board_power = previous_board_power;
            snapshot.previous_synergy_score = previous_synergy_score;
            snapshot.previous_positioning_score = previous_positioning_score;
            snapshot.strategic_coherence_pending_traits = strategic_coherence_pending_traits;
            snapshot.strategic_coherence_pending_failures = strategic_coherence_pending_failures;
            snapshot.strategic_coherence_episode_id = strategic_coherence_episode_id;
            snapshot.previous_reward_level = previous_reward_level;
            snapshot.last_combat_reward = last_combat_reward;
            snapshot.round_reward_total = round_reward_total;
            snapshot.total_reward = total_reward;
            snapshot.placement_reward_given = placement_reward_given;
            snapshot.movement_sequence_length = movement_sequence_length;
            snapshot.movement_sequence_round = movement_sequence_round;
            snapshot.movement_sequence_round_initialized = movement_sequence_round_initialized;
            snapshot.action_efficiency_history = action_efficiency_history;
            snapshot.last_item_action = last_item_action;
            return snapshot;
        }

        [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const {
            if (snapshot.version != Snapshot::kVersion ||
                snapshot.shop.has_value() != static_cast<bool>(shop) ||
                snapshot.item_engine.has_value() != static_cast<bool>(item_engine) ||
                !items::Set18ComponentPool::validate_snapshot(snapshot.pve_component_pool) ||
                !anti_loop.validate_snapshot(snapshot.anti_loop)) return false;
            if (snapshot.shop && !shop->validate_snapshot(*snapshot.shop)) return false;
            if (snapshot.item_engine &&
                !item_engine->validate_snapshot(*snapshot.item_engine)) return false;
            for (const auto& unit : snapshot.board)
                if (unit && (!unit->is_valid() || !unit->has_valid_star())) return false;
            for (const auto& unit : snapshot.bench)
                if (unit && (!unit->is_valid() || !unit->has_valid_star())) return false;
            return true;
        }

        bool restore_snapshot(const Snapshot& snapshot) {
            if (!validate_snapshot(snapshot)) return false;

            // Prepare all ordinary owning values before mutating the live player.
            auto candidate_bench = snapshot.bench;
            auto candidate_board = snapshot.board;
            auto candidate_pending_traits = snapshot.strategic_coherence_pending_traits;
            auto candidate_item_action = snapshot.last_item_action;
            if (snapshot.shop && !shop->restore_snapshot(*snapshot.shop)) return false;
            if (snapshot.item_engine &&
                !item_engine->restore_snapshot(*snapshot.item_engine)) return false;
            if (!pve_component_pool.restore_snapshot(snapshot.pve_component_pool) ||
                !anti_loop.restore_snapshot(snapshot.anti_loop)) return false;

            bench.swap(candidate_bench);
            board.swap(candidate_board);
            board_move_age = snapshot.board_move_age;
            actions_taken_this_round = snapshot.actions_taken_this_round;
            info = snapshot.info;
            action_masks = snapshot.action_masks;
            mask_generation = snapshot.mask_generation;
            move_preflight = snapshot.move_preflight;
            anti_loop_metrics = snapshot.anti_loop_metrics;
            economy = snapshot.economy;
            previous_board_power = snapshot.previous_board_power;
            previous_synergy_score = snapshot.previous_synergy_score;
            previous_positioning_score = snapshot.previous_positioning_score;
            strategic_coherence_pending_traits.swap(candidate_pending_traits);
            strategic_coherence_pending_failures = snapshot.strategic_coherence_pending_failures;
            strategic_coherence_episode_id = snapshot.strategic_coherence_episode_id;
            previous_reward_level = snapshot.previous_reward_level;
            last_combat_reward = snapshot.last_combat_reward;
            round_reward_total = snapshot.round_reward_total;
            total_reward = snapshot.total_reward;
            placement_reward_given = snapshot.placement_reward_given;
            movement_sequence_length = snapshot.movement_sequence_length;
            movement_sequence_round = snapshot.movement_sequence_round;
            movement_sequence_round_initialized = snapshot.movement_sequence_round_initialized;
            action_efficiency_history = snapshot.action_efficiency_history;
            last_item_action = std::move(candidate_item_action);
            return true;
        }

        PlayerTransition step(
            TFTEngine::Impl& lobby,
            std::size_t player_id,
            const PlayerAction& player_action
        );
    };
    const std::string engine_instance_id{generate_engine_instance_id()};
    std::uint64_t seed{0};
    std::uint64_t episode_id{0};
    std::uint64_t decision_sequence{0};
    mutable std::uint64_t audit_snapshot_generation{0};
    // Independent monotonic namespace for each player's published decision row.
    std::array<std::uint64_t, kPlayersPerLobby> player_decision_sequences{};
    static constexpr std::size_t kTemporalHistoryCapacity = 256;
    std::uint64_t temporal_event_sequence{0};
    bool temporal_history_truncated{false};
    std::vector<TemporalEvent> temporal_history;
    std::array<std::string, kPlayersPerLobby> latest_board_action_event_ids{};
    std::array<std::string, kPlayersPerLobby> latest_economic_action_event_ids{};
    std::array<std::uint64_t, kPlayersPerLobby> latest_board_action_sequences{};
    std::array<std::uint64_t, kPlayersPerLobby> latest_economic_action_sequences{};
    std::array<std::uint32_t, kPlayersPerLobby> latest_board_action_rounds{};
    std::array<std::uint32_t, kPlayersPerLobby> latest_economic_action_rounds{};

    void append_temporal_event(TemporalEvent event) {
        event.engine_instance_id = engine_instance_id;
        event.episode_id = episode_id;
        if (temporal_event_sequence == std::numeric_limits<std::uint64_t>::max())
            throw std::overflow_error("Sequencia do historico temporal esgotada.");
        event.global_sequence = ++temporal_event_sequence;
        if (event.event_id.empty()) {
            event.event_id = engine_instance_id + "/episode/" +
                std::to_string(episode_id) + "/temporal/" +
                std::to_string(event.global_sequence);
        }
        if (event.player_id >= 0 &&
            static_cast<std::size_t>(event.player_id) < kPlayersPerLobby) {
            event.player_sequence = player_decision_sequences[static_cast<std::size_t>(event.player_id)];
        }
        temporal_history.push_back(std::move(event));
        const auto current_round = round + 1;
        const auto old_size = temporal_history.size();
        temporal_history.erase(std::remove_if(temporal_history.begin(), temporal_history.end(),
            [current_round](const TemporalEvent& retained) {
                return retained.round > 0 && current_round >= retained.round && current_round - retained.round >= 8;
            }), temporal_history.end());
        if (temporal_history.size() != old_size) temporal_history_truncated = true;
        if (temporal_history.size() > kTemporalHistoryCapacity) {
            temporal_history_truncated = true;
            temporal_history.erase(temporal_history.begin(),
                temporal_history.begin() + static_cast<std::ptrdiff_t>(
                    temporal_history.size() - kTemporalHistoryCapacity));
        }
    }
    std::mt19937_64 matchmaking_rng{0};
    std::set<std::uint64_t> previous_matchups;

    std::uint32_t round{0};
    std::uint32_t stage{1};

    std::optional<std::int32_t> winner_id;
    std::vector<std::int32_t> ranking;

    std::unique_ptr<ChampionCatalog> catalog;
    std::string champion_catalog_fingerprint;
    std::optional<items::ItemCatalog> item_catalog;
    std::optional<combat::TraitCombatCatalog> trait_combat_catalog;
    // Catalog-derived recipe observations are immutable for this engine
    // instance and shared by every player's observation.
    std::array<std::array<float, kItemSemanticFeatureDim>, 100>
        recipe_observation_features{};
    std::array<std::string, 100> recipe_observation_item_ids{};
    std::unique_ptr<UnitPool> pool;
    std::unique_ptr<UnitInstanceFactory> unit_factory;

    // Board evaluation is read by observations, rewards and viewer snapshots.
    // The signature covers every mutable input used by the evaluator.
    mutable std::array<strategy::BoardEvaluationCache, kPlayersPerLobby>
        board_evaluation_cache{};

    // Uma instância C++ por jogador; o lobby coordena as oito.
    std::array<PlayerEnv, kPlayersPerLobby> player_envs{};
    // Per-player memoization survives decision snapshots; profile signatures
    // invalidate only the UUID whose semantic inputs actually changed.
    std::array<std::unique_ptr<items::ItemFitCache>, kPlayersPerLobby>
        strategic_item_fit_caches{};
    // Immutable projection of the active unit catalog, shared across players.
    std::vector<strategy::NativeCompositionUnitDefinition>
        native_composition_catalog;
    std::array<CompositionIntelligencePlayerState, kPlayersPerLobby> composition_intelligence_players{};
    struct CompositionOutcomeBaseline {
        std::uint64_t episode_id{0};
        std::uint32_t round{0};
        double hp{0.0};
        double board_score{0.0};
        bool valid{false};
    };
    std::array<CompositionOutcomeBaseline, kPlayersPerLobby>
        composition_outcome_baselines{};
    std::vector<composition_intelligence::CompositionCandidate> composition_intelligence_candidates;
    std::array<std::vector<composition_intelligence::CompositionCandidate>, kPlayersPerLobby>
        composition_intelligence_native_candidates{};
    std::array<std::vector<std::string>, kPlayersPerLobby>
        composition_intelligence_native_diagnostics{};
    std::vector<std::string> composition_intelligence_catalog_diagnostics;
    std::uint64_t composition_intelligence_sequence{0};
    bool composition_intelligence_enabled{false};
    bool composition_diagnostics_enabled{false};
    bool composition_diagnostics_debug{false};
    std::string composition_diagnostics_mode{"off"};
    std::array<std::unique_ptr<strategy::UnifiedStrategicRuntime>, kPlayersPerLobby>
        strategic_runtimes{};
    // Per-player idempotency ledgers for the read-only strategic action resolver.
    std::array<composition_intelligence::StrategicActionExecutor, kPlayersPerLobby>
        strategic_action_executors{};
    // Independent per-player planner commitment; never mirrored back as input
    std::array<strategy::StrategicCommitment, kPlayersPerLobby>
        strategic_planner_commitments{};
    std::array<std::uint64_t, kPlayersPerLobby>
        strategic_context_sequences{};
    std::array<std::optional<combat_evidence::SurvivalRiskEvidence>, kPlayersPerLobby>
        pending_combat_prediction_evidence{};
    std::vector<std::string> pending_combat_prediction_events;
    std::array<std::string, kPlayersPerLobby>
        strategic_external_active_identity{};
    std::array<std::uint64_t, kPlayersPerLobby>
        strategic_external_active_version{};
    std::array<std::string, kPlayersPerLobby> strategic_refresh_failure_reasons{};
    std::array<std::string, kPlayersPerLobby>
        strategic_pivot_generation_diagnostics{};
    std::array<std::vector<AuditUnitOpportunityCostSnapshot>, kPlayersPerLobby> strategic_opportunity_costs{};

    struct UnitBoardContributionEvidence {
        std::uint64_t match_id{0};
        std::uint32_t round{0};
        std::uint64_t combat_sequence{0};
        double unit_damage{0.0};
        double team_damage{0.0};
        double damage_share{0.0};
        bool available{false};
    };
    // Latest completed PvP damage share, attributed back to the persistent
    // board-unit UUID and then aggregated by champion for the next decision.
    std::array<std::unordered_map<std::int32_t, UnitBoardContributionEvidence>,
        kPlayersPerLobby> strategic_board_contribution_evidence{};

    std::string strategic_audit_path;


    // Serviços compartilhados pela lobby, não pertencem a um jogador.
    EconomyEngine economy_engine;
    CombatEngine combat_engine;
    // Audit-only combat evidence for the most recently resolved PvP preparation.
    std::uint64_t combat_sequence{0};
    std::vector<AuditCombatDamageEvent> last_combat_damage_events;
    bool combat_damage_events_truncated{false};
    std::vector<AuditCombatAttackEvent> last_combat_attack_events;
    bool combat_attack_events_truncated{false};
    std::vector<AuditCombatDeathEvent> last_combat_death_events;
    bool combat_death_events_truncated{false};
    // Latest completed round's authoritative per-player income breakdown.
    std::vector<AuditEconomyResolutionEvent> last_economy_resolution_events;
    // Exact balance transition caused by each resolved PvP win, separate from round income.
    std::vector<AuditPvpResultCreditEvent> last_pvp_result_credit_events;
    decision::ActionMaskEngine action_mask_engine;

    std::int32_t alive_players{
        static_cast<std::int32_t>(kPlayersPerLobby)
    };

    bool done{false};
    bool closed{false};

    // No treinamento, cada jogador recebe 15 ações por rodada; PASS também conta como ação.
    // São cinco ações adicionais para permitir mais compras, XP, rerolls e gestão de itens.
    // O viewer usa o temporizador de parede e não aplica este limite de ações.
    static constexpr std::uint32_t kMaxActionsPerRound = 15;
    std::array<std::uint32_t, kPlayersPerLobby> round_actions{};
    std::array<bool, kPlayersPerLobby> round_finished{};

    struct MatchmakingSnapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::string rng_state;
        std::set<std::uint64_t> previous_matchups;
    };

    [[nodiscard]] MatchmakingSnapshot capture_matchmaking_snapshot() const {
        return MatchmakingSnapshot{MatchmakingSnapshot::kVersion,
            counterfactual::capture_random_engine_state(matchmaking_rng), previous_matchups};
    }

    [[nodiscard]] static bool validate_matchmaking_snapshot(
        const MatchmakingSnapshot& snapshot) {
        if (snapshot.version != MatchmakingSnapshot::kVersion) return false;
        std::mt19937_64 candidate_rng;
        return counterfactual::restore_random_engine_state(candidate_rng, snapshot.rng_state);
    }

    bool restore_matchmaking_snapshot(const MatchmakingSnapshot& snapshot) {
        if (!validate_matchmaking_snapshot(snapshot)) return false;
        auto candidate_matchups = snapshot.previous_matchups;
        if (!counterfactual::restore_random_engine_state(matchmaking_rng, snapshot.rng_state)) return false;
        previous_matchups.swap(candidate_matchups);
        return true;
    }

    struct TemporalHistorySnapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::uint64_t event_sequence{0};
        bool truncated{false};
        std::vector<TemporalEvent> events;
        std::array<std::string, kPlayersPerLobby> latest_board_event_ids{};
        std::array<std::string, kPlayersPerLobby> latest_economic_event_ids{};
        std::array<std::uint64_t, kPlayersPerLobby> latest_board_sequences{};
        std::array<std::uint64_t, kPlayersPerLobby> latest_economic_sequences{};
        std::array<std::uint32_t, kPlayersPerLobby> latest_board_rounds{};
        std::array<std::uint32_t, kPlayersPerLobby> latest_economic_rounds{};
    };

    [[nodiscard]] TemporalHistorySnapshot capture_temporal_history_snapshot() const {
        return TemporalHistorySnapshot{TemporalHistorySnapshot::kVersion,
            temporal_event_sequence, temporal_history_truncated, temporal_history,
            latest_board_action_event_ids, latest_economic_action_event_ids,
            latest_board_action_sequences, latest_economic_action_sequences,
            latest_board_action_rounds, latest_economic_action_rounds};
    }

    [[nodiscard]] bool validate_temporal_history_snapshot(
        const TemporalHistorySnapshot& snapshot,
        const std::string& expected_engine_id,
        std::uint64_t expected_episode_id,
        const std::array<std::uint64_t, kPlayersPerLobby>& expected_player_sequences) const {
        if (snapshot.version != TemporalHistorySnapshot::kVersion ||
            snapshot.events.size() > kTemporalHistoryCapacity) return false;
        std::uint64_t previous_sequence = 0;
        std::unordered_set<std::string> event_ids;
        for (const auto& event : snapshot.events) {
            if (event.engine_instance_id != expected_engine_id ||
                event.episode_id != expected_episode_id || event.global_sequence == 0 ||
                event.global_sequence <= previous_sequence ||
                event.global_sequence > snapshot.event_sequence ||
                event.event_id.empty() || !event_ids.insert(event.event_id).second)
                return false;
            if (event.player_id >= 0 &&
                static_cast<std::size_t>(event.player_id) < kPlayersPerLobby &&
                event.player_sequence > expected_player_sequences[
                    static_cast<std::size_t>(event.player_id)]) return false;
            previous_sequence = event.global_sequence;
        }
        return true;
    }

    bool restore_temporal_history_snapshot(const TemporalHistorySnapshot& snapshot) {
        if (!validate_temporal_history_snapshot(snapshot, engine_instance_id, episode_id, player_decision_sequences)) return false;
        auto candidate_events = snapshot.events;
        temporal_history.swap(candidate_events);
        temporal_event_sequence = snapshot.event_sequence;
        temporal_history_truncated = snapshot.truncated;
        latest_board_action_event_ids = snapshot.latest_board_event_ids;
        latest_economic_action_event_ids = snapshot.latest_economic_event_ids;
        latest_board_action_sequences = snapshot.latest_board_sequences;
        latest_economic_action_sequences = snapshot.latest_economic_sequences;
        latest_board_action_rounds = snapshot.latest_board_rounds;
        latest_economic_action_rounds = snapshot.latest_economic_rounds;
        return true;
    }

    struct CombatEvidenceSnapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::uint64_t combat_sequence{0};
        std::vector<AuditCombatDamageEvent> damage;
        bool damage_truncated{false};
        std::vector<AuditCombatAttackEvent> attacks;
        bool attacks_truncated{false};
        std::vector<AuditCombatDeathEvent> deaths;
        bool deaths_truncated{false};
        std::vector<AuditEconomyResolutionEvent> economy_resolutions;
        std::vector<AuditPvpResultCreditEvent> pvp_credits;
    };

    [[nodiscard]] CombatEvidenceSnapshot capture_combat_evidence_snapshot() const {
        return CombatEvidenceSnapshot{CombatEvidenceSnapshot::kVersion, combat_sequence,
            last_combat_damage_events, combat_damage_events_truncated,
            last_combat_attack_events, combat_attack_events_truncated,
            last_combat_death_events, combat_death_events_truncated,
            last_economy_resolution_events, last_pvp_result_credit_events};
    }

    [[nodiscard]] static bool validate_combat_evidence_snapshot(
        const CombatEvidenceSnapshot& snapshot) noexcept {
        if (snapshot.version != CombatEvidenceSnapshot::kVersion) return false;
        for (const auto& event : snapshot.damage)
            if (event.combat_sequence > snapshot.combat_sequence) return false;
        for (const auto& event : snapshot.attacks)
            if (event.combat_sequence > snapshot.combat_sequence) return false;
        for (const auto& event : snapshot.deaths)
            if (event.combat_sequence > snapshot.combat_sequence) return false;
        for (const auto& event : snapshot.pvp_credits)
            if (event.combat_sequence > snapshot.combat_sequence) return false;
        return true;
    }

    bool restore_combat_evidence_snapshot(const CombatEvidenceSnapshot& snapshot) {
        if (!validate_combat_evidence_snapshot(snapshot)) return false;
        auto damage = snapshot.damage;
        auto attacks = snapshot.attacks;
        auto deaths = snapshot.deaths;
        auto economy = snapshot.economy_resolutions;
        auto credits = snapshot.pvp_credits;
        last_combat_damage_events.swap(damage);
        last_combat_attack_events.swap(attacks);
        last_combat_death_events.swap(deaths);
        last_economy_resolution_events.swap(economy);
        last_pvp_result_credit_events.swap(credits);
        combat_sequence = snapshot.combat_sequence;
        combat_damage_events_truncated = snapshot.damage_truncated;
        combat_attack_events_truncated = snapshot.attacks_truncated;
        combat_death_events_truncated = snapshot.deaths_truncated;
        return true;
    }

    std::unordered_map<std::string, std::vector<int>> trait_milestones;
    // Same insertion order as UnitManager.get_all_champions() -> traits.
    std::vector<std::string> observation_trait_names;

    struct Snapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::string engine_instance_id;
        std::string champion_catalog_fingerprint;
        std::string item_catalog_set_id;
        std::string strategic_audit_path;
        std::uint64_t seed{0};
        std::uint64_t episode_id{0};
        std::uint64_t decision_sequence{0};
        std::uint64_t audit_snapshot_generation{0};
        std::array<std::uint64_t, kPlayersPerLobby> player_decision_sequences{};
        MatchmakingSnapshot matchmaking;
        TemporalHistorySnapshot temporal;
        CombatEvidenceSnapshot combat;
        std::uint32_t round{0};
        std::uint32_t stage{1};
        std::optional<std::int32_t> winner_id;
        std::vector<std::int32_t> ranking;
        std::optional<UnitPool::Snapshot> pool;
        std::optional<UnitInstanceFactory::Snapshot> unit_factory;
        std::array<PlayerEnv::Snapshot, kPlayersPerLobby> players{};
        std::array<CompositionIntelligencePlayerState::Snapshot, kPlayersPerLobby>
            composition_players{};
        std::array<CompositionOutcomeBaseline, kPlayersPerLobby> composition_outcome_baselines{};
        std::vector<composition_intelligence::CompositionCandidate> composition_candidates;
        std::array<std::vector<composition_intelligence::CompositionCandidate>, kPlayersPerLobby>
            native_composition_candidates{};
        std::array<std::vector<std::string>, kPlayersPerLobby> native_composition_diagnostics{};
        std::vector<std::string> composition_catalog_diagnostics;
        std::uint64_t composition_sequence{0};
        bool composition_enabled{false};
        bool composition_diagnostics_enabled{false};
        bool composition_diagnostics_debug{false};
        std::string composition_diagnostics_mode;
        std::array<std::optional<strategy::UnifiedStrategicRuntime::Snapshot>, kPlayersPerLobby>
            strategic_runtimes{};
        std::array<composition_intelligence::StrategicActionExecutor::Snapshot, kPlayersPerLobby>
            strategic_action_executors{};
        std::array<strategy::StrategicCommitment, kPlayersPerLobby> strategic_commitments{};
        std::array<std::uint64_t, kPlayersPerLobby> strategic_context_sequences{};
        std::array<std::optional<combat_evidence::SurvivalRiskEvidence>, kPlayersPerLobby>
            pending_combat_prediction_evidence{};
        std::vector<std::string> pending_combat_prediction_events;
        std::array<std::string, kPlayersPerLobby> strategic_external_active_identity{};
        std::array<std::uint64_t, kPlayersPerLobby> strategic_external_active_version{};
        std::array<std::string, kPlayersPerLobby> strategic_refresh_failure_reasons{};
        std::array<std::string, kPlayersPerLobby> strategic_pivot_generation_diagnostics{};
        std::array<std::vector<AuditUnitOpportunityCostSnapshot>, kPlayersPerLobby>
            strategic_opportunity_costs{};
        std::array<std::unordered_map<std::int32_t, UnitBoardContributionEvidence>,
            kPlayersPerLobby> strategic_board_contribution_evidence{};
        std::int32_t alive_players{static_cast<std::int32_t>(kPlayersPerLobby)};
        bool done{false};
        bool closed{false};
        std::array<std::uint32_t, kPlayersPerLobby> round_actions{};
        std::array<bool, kPlayersPerLobby> round_finished{};
    };

    [[nodiscard]] Snapshot capture_snapshot() const {
        Snapshot snapshot;
        snapshot.engine_instance_id = engine_instance_id;
        snapshot.champion_catalog_fingerprint = champion_catalog_fingerprint;
        snapshot.item_catalog_set_id = item_catalog ? item_catalog->set_id : std::string{};
        snapshot.strategic_audit_path = strategic_audit_path;
        snapshot.seed = seed;
        snapshot.episode_id = episode_id;
        snapshot.decision_sequence = decision_sequence;
        snapshot.audit_snapshot_generation = audit_snapshot_generation;
        snapshot.player_decision_sequences = player_decision_sequences;
        snapshot.matchmaking = capture_matchmaking_snapshot();
        snapshot.temporal = capture_temporal_history_snapshot();
        snapshot.combat = capture_combat_evidence_snapshot();
        snapshot.round = round;
        snapshot.stage = stage;
        snapshot.winner_id = winner_id;
        snapshot.ranking = ranking;
        if (pool) snapshot.pool = pool->capture_snapshot();
        if (unit_factory) snapshot.unit_factory = unit_factory->capture_snapshot();
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            snapshot.players[i] = player_envs[i].capture_snapshot();
            snapshot.composition_players[i] = composition_intelligence_players[i].capture_snapshot();
            if (strategic_runtimes[i])
                snapshot.strategic_runtimes[i] = strategic_runtimes[i]->capture_snapshot();
            snapshot.strategic_action_executors[i] =
                strategic_action_executors[i].capture_snapshot();
        }
        snapshot.composition_outcome_baselines = composition_outcome_baselines;
        snapshot.composition_candidates = composition_intelligence_candidates;
        snapshot.native_composition_candidates = composition_intelligence_native_candidates;
        snapshot.native_composition_diagnostics = composition_intelligence_native_diagnostics;
        snapshot.composition_catalog_diagnostics = composition_intelligence_catalog_diagnostics;
        snapshot.composition_sequence = composition_intelligence_sequence;
        snapshot.composition_enabled = composition_intelligence_enabled;
        snapshot.composition_diagnostics_enabled = composition_diagnostics_enabled;
        snapshot.composition_diagnostics_debug = composition_diagnostics_debug;
        snapshot.composition_diagnostics_mode = composition_diagnostics_mode;
        snapshot.strategic_commitments = strategic_planner_commitments;
        snapshot.strategic_context_sequences = strategic_context_sequences;
        snapshot.pending_combat_prediction_evidence = pending_combat_prediction_evidence;
        snapshot.pending_combat_prediction_events = pending_combat_prediction_events;
        snapshot.strategic_external_active_identity = strategic_external_active_identity;
        snapshot.strategic_external_active_version = strategic_external_active_version;
        snapshot.strategic_refresh_failure_reasons = strategic_refresh_failure_reasons;
        snapshot.strategic_pivot_generation_diagnostics = strategic_pivot_generation_diagnostics;
        snapshot.strategic_opportunity_costs = strategic_opportunity_costs;
        snapshot.strategic_board_contribution_evidence = strategic_board_contribution_evidence;
        snapshot.alive_players = alive_players;
        snapshot.done = done;
        snapshot.closed = closed;
        snapshot.round_actions = round_actions;
        snapshot.round_finished = round_finished;
        return snapshot;
    }

    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const {
        if (snapshot.version != Snapshot::kVersion ||
            snapshot.engine_instance_id != engine_instance_id ||
            snapshot.champion_catalog_fingerprint != champion_catalog_fingerprint ||
            snapshot.item_catalog_set_id != (item_catalog ? item_catalog->set_id : std::string{}) ||
            snapshot.strategic_audit_path != strategic_audit_path ||
            snapshot.pool.has_value() != static_cast<bool>(pool) ||
            snapshot.unit_factory.has_value() != static_cast<bool>(unit_factory) ||
            !validate_matchmaking_snapshot(snapshot.matchmaking) ||
            !validate_temporal_history_snapshot(snapshot.temporal, snapshot.engine_instance_id,
                snapshot.episode_id, snapshot.player_decision_sequences) ||
            !validate_combat_evidence_snapshot(snapshot.combat) ||
            (snapshot.pool && !pool->validate_snapshot(*snapshot.pool)) ||
            (snapshot.unit_factory && !unit_factory->validate_snapshot(*snapshot.unit_factory)) ||
            snapshot.alive_players < 0 ||
            snapshot.alive_players > static_cast<std::int32_t>(kPlayersPerLobby))
            return false;

        if (!snapshot.pool || !snapshot.unit_factory) return false;

        std::unordered_set<std::string> active_uuids;
        std::unordered_map<std::int32_t, std::int32_t> owned_by_champion;
        const auto register_unit = [&](const std::optional<UnitInstance>& unit) {
            if (!unit) return true;
            if (!unit->is_valid() || !unit->has_valid_star() ||
                pool->initial_count(unit->champion_internal_id) <= 0 ||
                !snapshot.unit_factory->issued_uuids.contains(unit->uuid) ||
                !active_uuids.insert(unit->uuid).second) return false;
            // UnitPool tracks physical copies, while the board/bench stores
            // one UnitInstance per merged star tier (3 copies at 2-star,
            // 9 at 3-star). Count the underlying copies, not UUID objects,
            // or any legitimate upgraded roster invalidates its checkpoint.
            owned_by_champion[unit->champion_internal_id] += star_copies(unit->star);
            return true;
        };
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (!player_envs[i].validate_snapshot(snapshot.players[i]) ||
                !composition_intelligence_players[i].validate_snapshot(snapshot.composition_players[i]) ||
                !composition_intelligence::StrategicActionExecutor::validate_snapshot(snapshot.strategic_action_executors[i]) ||
                snapshot.strategic_runtimes[i].has_value() != static_cast<bool>(strategic_runtimes[i]))
                return false;
            if (snapshot.strategic_runtimes[i] &&
                !strategic_runtimes[i]->validate_snapshot(*snapshot.strategic_runtimes[i]))
                return false;
            if (!snapshot.players[i].pve_component_pool.components.empty()) {
                if (!item_catalog) return false;
                for (const auto& component_id :
                     snapshot.players[i].pve_component_pool.components) {
                    const auto known = std::find_if(item_catalog->pve_loot_components.begin(),
                        item_catalog->pve_loot_components.end(),
                        [&](const auto& id) { return id == component_id; });
                    if (known == item_catalog->pve_loot_components.end()) return false;
                }
            }
            if (snapshot.strategic_runtimes[i]) {
                const auto& composition_active = snapshot.composition_players[i].active.active;
                const auto& pivot_active =
                    snapshot.strategic_runtimes[i]->machine.pivot.composition.active;
                if (composition_active.has_value() != pivot_active.has_value()) return false;
                if (composition_active &&
                    (composition_active->version != pivot_active->version ||
                     composition_active->candidate.composition_id !=
                        pivot_active->candidate.composition_id)) return false;
            }
            for (const auto& unit : snapshot.players[i].board)
                if (!register_unit(unit)) return false;
            for (const auto& unit : snapshot.players[i].bench)
                if (!register_unit(unit)) return false;
            if (snapshot.players[i].shop) {
                for (const auto& offer : snapshot.players[i].shop->offers)
                    if (!register_unit(offer)) return false;
            }
        }
        for (const auto& player : snapshot.players) {
            if (!player.item_engine) continue;
            for (const auto& [unit_uuid, _] : player.item_engine->equipped)
                if (!active_uuids.contains(unit_uuid)) return false;
        }
        if (!snapshot.pool || !snapshot.unit_factory) return false;
        for (const auto& [champion_id, available] : snapshot.pool->available_by_champion) {
            if (pool->initial_count(champion_id) != available + owned_by_champion[champion_id])
                return false;
        }
        return true;
    }

    bool apply_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;

        // All owner contracts are validated against the same immutable
        // identity/fingerprint envelope before the first mutation.
        if (!pool->restore_snapshot(*snapshot.pool) ||
            !unit_factory->restore_snapshot(*snapshot.unit_factory)) return false;
        seed = snapshot.seed;
        episode_id = snapshot.episode_id;
        decision_sequence = snapshot.decision_sequence;
        audit_snapshot_generation = snapshot.audit_snapshot_generation;
        player_decision_sequences = snapshot.player_decision_sequences;
        round = snapshot.round;
        stage = snapshot.stage;
        winner_id = snapshot.winner_id;
        ranking = snapshot.ranking;
        if (!restore_matchmaking_snapshot(snapshot.matchmaking)) return false;
        temporal_history = snapshot.temporal.events;
        temporal_event_sequence = snapshot.temporal.event_sequence;
        temporal_history_truncated = snapshot.temporal.truncated;
        latest_board_action_event_ids = snapshot.temporal.latest_board_event_ids;
        latest_economic_action_event_ids = snapshot.temporal.latest_economic_event_ids;
        latest_board_action_sequences = snapshot.temporal.latest_board_sequences;
        latest_economic_action_sequences = snapshot.temporal.latest_economic_sequences;
        latest_board_action_rounds = snapshot.temporal.latest_board_rounds;
        latest_economic_action_rounds = snapshot.temporal.latest_economic_rounds;
        combat_sequence = snapshot.combat.combat_sequence;
        last_combat_damage_events = snapshot.combat.damage;
        combat_damage_events_truncated = snapshot.combat.damage_truncated;
        last_combat_attack_events = snapshot.combat.attacks;
        combat_attack_events_truncated = snapshot.combat.attacks_truncated;
        last_combat_death_events = snapshot.combat.deaths;
        combat_death_events_truncated = snapshot.combat.deaths_truncated;
        last_economy_resolution_events = snapshot.combat.economy_resolutions;
        last_pvp_result_credit_events = snapshot.combat.pvp_credits;

        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (!player_envs[i].restore_snapshot(snapshot.players[i]) ||
                !composition_intelligence_players[i].restore_snapshot(snapshot.composition_players[i]))
                return false;
            if (snapshot.strategic_runtimes[i] &&
                !strategic_runtimes[i]->restore_snapshot(*snapshot.strategic_runtimes[i]))
                return false;
            if (!strategic_action_executors[i].restore_snapshot(snapshot.strategic_action_executors[i]))
                return false;
        }
        composition_outcome_baselines = snapshot.composition_outcome_baselines;
        composition_intelligence_candidates = snapshot.composition_candidates;
        composition_intelligence_native_candidates = snapshot.native_composition_candidates;
        composition_intelligence_native_diagnostics = snapshot.native_composition_diagnostics;
        composition_intelligence_catalog_diagnostics = snapshot.composition_catalog_diagnostics;
        composition_intelligence_sequence = snapshot.composition_sequence;
        composition_intelligence_enabled = snapshot.composition_enabled;
        composition_diagnostics_enabled = snapshot.composition_diagnostics_enabled;
        composition_diagnostics_debug = snapshot.composition_diagnostics_debug;
        composition_diagnostics_mode = snapshot.composition_diagnostics_mode;
        strategic_planner_commitments = snapshot.strategic_commitments;
        strategic_context_sequences = snapshot.strategic_context_sequences;
        pending_combat_prediction_evidence = snapshot.pending_combat_prediction_evidence;
        pending_combat_prediction_events = snapshot.pending_combat_prediction_events;
        strategic_external_active_identity = snapshot.strategic_external_active_identity;
        strategic_external_active_version = snapshot.strategic_external_active_version;
        strategic_refresh_failure_reasons = snapshot.strategic_refresh_failure_reasons;
        strategic_pivot_generation_diagnostics = snapshot.strategic_pivot_generation_diagnostics;
        strategic_opportunity_costs = snapshot.strategic_opportunity_costs;
        strategic_board_contribution_evidence = snapshot.strategic_board_contribution_evidence;
        alive_players = snapshot.alive_players;
        done = snapshot.done;
        closed = snapshot.closed;
        round_actions = snapshot.round_actions;
        round_finished = snapshot.round_finished;

        for (auto& cache : board_evaluation_cache) cache.invalidate();
        for (auto& cache : strategic_item_fit_caches) if (cache) cache->clear();
        return true;
    }

    bool restore_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;

        // Capture the current complete state before the first mutation. If any
        // owner restore rejects or throws during allocation, restore the prior
        // checkpoint before returning; if rollback itself cannot complete,
        // terminate rather than leave a live Engine in a mixed state.
        auto rollback = capture_snapshot();
        try {
            if (apply_snapshot(snapshot)) return true;
        } catch (...) {
        }
        try {
            if (apply_snapshot(rollback)) return false;
        } catch (...) {
        }
        std::terminate();
    }

    static std::string build_catalog_fingerprint(const ChampionCatalog& source) {
        nlohmann::json identity = nlohmann::json::array();
        for (const auto& champion : source.all()) {
            nlohmann::json row;
            row["internal_id"] = champion.internal_id;
            row["api_name"] = champion.api_name;
            row["character_name"] = champion.character_name;
            row["name"] = champion.name;
            row["cost"] = champion.cost;
            row["role"] = champion.role;
            row["role_name"] = champion.role_name;
            row["traits"] = champion.traits;
            row["stats"] = {
                {"max_hp", champion.stats.max_hp},
                {"attack_damage", champion.stats.attack_damage},
                {"attack_speed", champion.stats.attack_speed},
                {"armor", champion.stats.armor},
                {"magic_resist", champion.stats.magic_resist},
                {"attack_range", champion.stats.attack_range}
            };
            row["combat_profile"] = {
                {"role", champion.combat_profile.role},
                {"role_name", champion.combat_profile.role_name},
                {"frontline", champion.combat_profile.frontline},
                {"backline", champion.combat_profile.backline},
                {"is_tank", champion.combat_profile.is_tank},
                {"is_carry", champion.combat_profile.is_carry},
                {"is_support", champion.combat_profile.is_support},
                {"is_fighter", champion.combat_profile.is_fighter},
                {"is_assassin", champion.combat_profile.is_assassin},
                {"attack_range", champion.combat_profile.attack_range},
                {"attack_speed", champion.combat_profile.attack_speed},
                {"attack_damage", champion.combat_profile.attack_damage},
                {"armor", champion.combat_profile.armor},
                {"magic_resist", champion.combat_profile.magic_resist},
                {"max_hp", champion.combat_profile.max_hp},
                {"max_mana", champion.combat_profile.max_mana}
            };
            row["ability"] = {
                {"name", champion.ability.name},
                {"description", champion.ability.description},
                {"icon", champion.ability.icon}
            };
            row["ability"]["variables"] = nlohmann::json::array();
            for (const auto& variable : champion.ability.variables) {
                row["ability"]["variables"].push_back({
                    {"name", variable.name}, {"values", variable.values}
                });
            }
            row["icon"] = champion.icon;
            row["square_icon"] = champion.square_icon;
            row["tile_icon"] = champion.tile_icon;
            identity.push_back(std::move(row));
        }
        return semantic::sha256_hex(identity.dump(-1, ' ', false));
    }

    explicit Impl(
        std::uint64_t initial_seed,
        const std::string& catalog_path,
        const std::string& item_catalog_path
    ) : seed(initial_seed),
        matchmaking_rng(initial_seed) {
        const std::string resolved_path =
            catalog_path.empty()
                ? TFT_DEFAULT_CATALOG_PATH
                : catalog_path;

        catalog = std::make_unique<ChampionCatalog>(
            resolved_path
        );
        champion_catalog_fingerprint = build_catalog_fingerprint(*catalog);

        const char* feature_enabled = std::getenv("TFT_COMPOSITION_INTELLIGENCE_ENABLED");
        composition_intelligence_enabled = feature_enabled &&
            (std::string(feature_enabled) == "1" ||
             std::string(feature_enabled) == "true" ||
             std::string(feature_enabled) == "yes");

        // Full composition diagnostics are an opt-in Viewer facility. Training
        // must remain free of audit serialization even if a shell/user profile
        // happens to export TFT_COMPOSITION_DIAGNOSTICS_MODE.
        const char* viewer_diagnostics = std::getenv("TFT_VIEWER_DIAGNOSTICS");
        const bool viewer_diagnostics_enabled = viewer_diagnostics &&
            (std::string(viewer_diagnostics) == "1" ||
             std::string(viewer_diagnostics) == "true" ||
             std::string(viewer_diagnostics) == "yes");
        const char* diagnostics_mode = viewer_diagnostics_enabled
            ? std::getenv("TFT_COMPOSITION_DIAGNOSTICS_MODE") : nullptr;
        composition_diagnostics_mode = diagnostics_mode && *diagnostics_mode
            ? std::string(diagnostics_mode) : std::string("off");
        if (composition_diagnostics_mode == "audit" || composition_diagnostics_mode == "debug") {
            composition_diagnostics_enabled = true;
            composition_diagnostics_debug = composition_diagnostics_mode == "debug";
        } else if (composition_diagnostics_mode != "off") {
            throw std::invalid_argument(
                "TFT_COMPOSITION_DIAGNOSTICS_MODE must be off, audit or debug.");
        }

        if (composition_intelligence_enabled) {
        try {
            const char* configured_meta = std::getenv("TFT_OPGG_META_CATALOG");
            const std::string meta_path = configured_meta && *configured_meta
                ? configured_meta : "data/opgg_tft_meta.json";
            std::ifstream meta_file(meta_path);
            if (!meta_file) {
                composition_intelligence_catalog_diagnostics.push_back("OP.GG catalog unavailable: " + meta_path);
            } else {
                nlohmann::json meta;
                meta_file >> meta;
                const auto adapted = composition_intelligence::OppgCompositionAdapter::adapt(meta, catalog->all());
                composition_intelligence_candidates = adapted.candidates;
                composition_intelligence_catalog_diagnostics = adapted.diagnostics;
                if (adapted.candidates.empty())
                    composition_intelligence_catalog_diagnostics.push_back("No OP.GG composition candidate passed native catalog validation");
            }
        } catch (const std::exception& error) {
            composition_intelligence_catalog_diagnostics.push_back(std::string("OP.GG catalog adaptation failed: ") + error.what());
            composition_intelligence_candidates.clear();
        }
        }

        // The generated, versioned active-set catalog is the default. An
        // explicit path still supports controlled fixtures and set-specific runs.
        const std::string resolved_item_catalog_path =
            item_catalog_path.empty()
                ? TFT_DEFAULT_ITEM_CATALOG_PATH
                : item_catalog_path;
        if (!resolved_item_catalog_path.empty()) {
            std::ifstream item_file(resolved_item_catalog_path);
            if (!item_file) {
                throw std::runtime_error(
                    "Nao foi possivel abrir catalogo de itens: " +
                    resolved_item_catalog_path
                );
            }
            item_catalog = items::load_item_catalog(item_file);
        }

        const char* configured_trait_catalog = std::getenv("TFT_TRAIT_COMBAT_CATALOG");
        std::string resolved_trait_catalog_path =
            configured_trait_catalog && *configured_trait_catalog
                ? configured_trait_catalog
                : TFT_DEFAULT_TRAIT_COMBAT_CATALOG_PATH;
        std::ifstream trait_file(resolved_trait_catalog_path);
        if (!trait_file && !(configured_trait_catalog && *configured_trait_catalog)) {
            // CTest and native tools may execute from cpp/ or cpp/build/.
            for (const auto* candidate : {
                    "../data/trait_combat_effects.json",
                    "../../data/trait_combat_effects.json"}) {
                trait_file.clear();
                trait_file.open(candidate);
                if (trait_file) {
                    resolved_trait_catalog_path = candidate;
                    break;
                }
            }
        }
        if (!trait_file) {
            throw std::runtime_error(
                "Nao foi possivel abrir catalogo de efeitos de traits: " +
                resolved_trait_catalog_path
            );
        }
        trait_combat_catalog = combat::load_trait_combat_catalog(trait_file);
        if (item_catalog && trait_combat_catalog &&
            item_catalog->set_id != trait_combat_catalog->set_id) {
            // A mismatched trait catalog is not safe to apply. Keep the
            // engine usable for fixtures/alternate sets and leave trait
            // effect coverage incomplete rather than loading foreign effects.
            trait_combat_catalog.reset();
        }

        // Recipes and their encoded attributes depend only on the loaded item
        // catalog. Build the exact same symmetric 10x10 mapping once, rather
        // than repeating catalog searches and feature encoding per player and
        // observation. Iteration order intentionally matches the old path.
        if (item_catalog) {
            for (const auto& definition : item_catalog->items) {
                if (definition.recipe_components[0].empty() ||
                    definition.recipe_components[1].empty()) continue;
                const auto first = std::find_if(item_catalog->components.begin(),
                    item_catalog->components.end(), [&](const auto& entry) {
                        return entry.first == definition.recipe_components[0];
                    });
                const auto second = std::find_if(item_catalog->components.begin(),
                    item_catalog->components.end(), [&](const auto& entry) {
                        return entry.first == definition.recipe_components[1];
                    });
                if (first == item_catalog->components.end() ||
                    second == item_catalog->components.end()) continue;
                const auto a = static_cast<std::size_t>(
                    std::distance(item_catalog->components.begin(), first));
                const auto b = static_cast<std::size_t>(
                    std::distance(item_catalog->components.begin(), second));
                if (a >= 10 || b >= 10) continue;
                const auto encoded = encode_item_semantic_features(definition);
                recipe_observation_features[a * 10 + b] = encoded;
                recipe_observation_features[b * 10 + a] = encoded;
                recipe_observation_item_ids[a * 10 + b] = definition.id;
                recipe_observation_item_ids[b * 10 + a] = definition.id;
            }
        }

        for (const auto& champion : catalog->all()) {
            for (const auto& trait : champion.traits) {
                if (std::find(observation_trait_names.begin(),
                              observation_trait_names.end(), trait)
                    == observation_trait_names.end()) {
                    observation_trait_names.push_back(trait);
                }
            }
        }

        // Load actual active-set milestones. Prefer traits.json beside the
        // selected unit catalog; custom/test catalogs may use the repository
        // default. A present but malformed file is an error, never a silent
        // fallback to generic 2-unit milestones.
        const auto separator = resolved_path.find_last_of("/\\");
        const auto directory = separator == std::string::npos
            ? std::string{}
            : resolved_path.substr(0, separator + 1);
        std::string traits_path = directory + "traits.json";
        std::ifstream traits_file(traits_path);
#ifdef TFT_DEFAULT_TRAITS_PATH
        if (!traits_file) {
            traits_path = TFT_DEFAULT_TRAITS_PATH;
            traits_file.clear();
            traits_file.open(traits_path);
        }
#endif
        if (!traits_file) {
            throw std::runtime_error("Nao foi possivel abrir catalogo de traits: " + traits_path);
        }
        trait_milestones = load_trait_milestones(traits_file);

        pool = std::make_unique<UnitPool>(*catalog);

        unit_factory = std::make_unique<UnitInstanceFactory>(
            *catalog,
            seed
        );

        initialize_players();
    }

    void ensure_open() const {
        if (closed) {
            throw std::runtime_error(
                "TFTEngine ja foi fechado."
            );
        }
    }

    // ========================================================
    // ESTADO DE DECISÃO E SNAPSHOTS
    // ========================================================

    decision::PlayerState build_decision_state(
        std::size_t player_index
    ) const {
        decision::PlayerState state;

        state.player_id =
            static_cast<std::int64_t>(player_index);

        state.is_alive = player_envs[player_index].info.alive;

        const auto& economy = player_envs[player_index].economy;

        state.economy.gold = economy.gold;
        state.economy.level = economy.level;
        state.economy.max_level = EconomyEngine::MAX_LEVEL;
        state.economy.current_xp = economy.xp;
        state.economy.xp_to_next_level =
            economy_engine.get_xp_to_next(economy);
        state.economy.reroll_cost =
            EconomyEngine::REROLL_COST;
        state.economy.xp_purchase_cost =
            EconomyEngine::BUY_XP_COST;

        const auto snapshot = [this](
            const std::optional<UnitInstance>& instance
        ) -> std::optional<decision::UnitSnapshot> {
            if (!instance.has_value()) {
                return std::nullopt;
            }

            decision::UnitSnapshot unit;

            unit.identity.uuid = instance->uuid;
            unit.identity.id = instance->champion_internal_id;
            unit.identity.textual_id = instance->champion_id;

            unit.identity.star = static_cast<std::uint8_t>(
                std::clamp(instance->star, 1, 3)
            );

            const auto* definition =
                catalog->find_by_id(
                    instance->champion_internal_id
                );

            unit.cost = static_cast<std::uint8_t>(
                definition
                    ? std::clamp(definition->cost, 1, 5)
                    : 1
            );

            unit.available = true;

            return unit;
        };

        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            state.board[slot] =
                snapshot(player_envs[player_index].board[slot]);
        }

        for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
            state.bench[slot] =
                snapshot(player_envs[player_index].bench[slot]);
        }

        for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
            const auto* offer =
                player_envs[player_index].shop->get_unit(
                    static_cast<std::int32_t>(slot)
                );

            if (offer) {
                state.shop[slot] = snapshot(
                    std::optional<UnitInstance>{*offer}
                );
            }
        }

        return state;
    }

    // Read-only mask snapshot for strategic recommendation validation. Kept
    // outside the Shadow evaluation block so the PPO isolation boundary can
    // distinguish this const legality query from any policy/mask mutation.
    void populate_strategic_action_masks(
        std::size_t player_index,
        composition_intelligence::StrategicActionNativeSnapshot& target
    ) const {
        try {
            const auto native_state = build_decision_state(player_index);
            target.gold = native_state.economy.gold;
            target.alive = native_state.is_alive;
            const auto batch = action_mask_engine.generate_masks(
                native_state, player_envs[player_index].anti_loop);
            target.masks.type_mask = batch.type_mask;
            target.masks.shop_mask = batch.shop_mask;
            target.masks.bench_source_mask = batch.bench_source_mask;
            target.masks.board_target_mask = batch.board_target_mask;
            target.masks.board_source_mask = batch.board_source_mask;
            target.masks.bench_move_source_mask = batch.bench_move_source_mask;
            for (std::size_t source = 0; source < kBoardSlots; ++source) {
                for (std::size_t destination = 0; destination < kBoardSlots; ++destination) {
                    target.masks.board_move_target_masks[
                        source * kBoardSlots + destination] =
                            batch.board_move_target_masks[source][destination];
                }
            }
            for (std::size_t source = 0; source < kBenchSlots; ++source) {
                for (std::size_t destination = 0; destination < kBoardSlots; ++destination) {
                    target.masks.bench_to_board_target_masks[
                        source * kBoardSlots + destination] =
                            batch.bench_to_board_target_masks[source][destination];
                }
            }
        } catch (const std::exception& mask_error) {
            target.mask_generation_error = mask_error.what();
        } catch (...) {
            target.mask_generation_error = "unknown_native_mask_error";
        }
    }

    void register_position_state(std::size_t player_index) {
        const auto state =
            build_decision_state(player_index);

        const auto signature =
            player_envs[player_index].anti_loop
                .make_board_signature(state);

        (void)player_envs[player_index].anti_loop
            .register_state(signature);
    }

    // ========================================================
    // MÁSCARAS DE AÇÃO
    // ========================================================

    // Shared semantic item profile. It is built from observed champion/item
    // preferred carry/core traits are derived from the canonical active composition.
    std::vector<items::UnitProfile> semantic_item_unit_profiles(std::size_t player_index) const {
        std::vector<items::UnitProfile> profiles;
        profiles.reserve(kBoardSlots + kBenchSlots);
        const auto& player = player_envs[player_index];
        const auto active = composition_intelligence_players[player_index].active.current();
        std::vector<std::string> preferred_traits;
        std::unordered_set<std::int32_t> active_unit_ids;
        if (active) {
            for (const auto& target : active->candidate.units) {
                active_unit_ids.insert(target.champion_id);
                if (!target.core) continue;
                const auto* definition = catalog->find_by_id(target.champion_id);
                if (definition)
                    preferred_traits.insert(preferred_traits.end(),
                        definition->traits.begin(), definition->traits.end());
            }
            if (preferred_traits.empty()) {
                for (const auto& target : active->candidate.units) {
                    const auto* definition = catalog->find_by_id(target.champion_id);
                    if (definition)
                        preferred_traits.insert(preferred_traits.end(),
                            definition->traits.begin(), definition->traits.end());
                }
            }
        }
        std::sort(preferred_traits.begin(), preferred_traits.end());
        preferred_traits.erase(std::unique(preferred_traits.begin(),
            preferred_traits.end()), preferred_traits.end());

        const auto append = [&](const UnitInstance& unit, bool frontline, bool backline) {
            const auto* def = catalog->find_by_id(unit.champion_internal_id);
            if (!def || unit.uuid.empty()) return;
            const auto& stats = def->stats;
            const auto& combat = def->combat_profile;
            strategy::UnitCombatSignals signals;
            signals.base_role = combat.role;
            signals.attack_range = stats.attack_range > 0.0
                ? stats.attack_range : combat.attack_range;
            signals.max_health = stats.max_hp;
            signals.armor = stats.armor;
            signals.magic_resist = stats.magic_resist;
            signals.attack_damage = stats.attack_damage;
            signals.attack_speed = stats.attack_speed;
            signals.ability_text = def->ability.description + " " + def->ability.name;
            for (const auto& item : unit.items) {
                signals.item_health += item.health;
                signals.item_armor += item.armor;
                signals.item_magic_resist += item.magic_resist;
                signals.item_attack_damage += item.attack_damage;
                signals.item_attack_speed += item.attack_speed;
                signals.item_ability_power += item.ability_power;
                signals.item_crit += item.critical_strike_chance;
            }
            const auto classification = strategy::UnitCombatClassifier::classify(signals);
            std::size_t matching_traits = 0;
            for (const auto& trait : def->traits)
                if (std::find(preferred_traits.begin(), preferred_traits.end(), trait) !=
                    preferred_traits.end()) ++matching_traits;
            const double trait_fit = preferred_traits.empty() ? 0.0 :
                static_cast<double>(matching_traits) /
                    static_cast<double>(preferred_traits.size());
            const double composition_fit = active_unit_ids.count(def->internal_id)
                ? 1.0 : std::clamp(trait_fit, 0.0, 1.0);
            profiles.push_back(items::UnitProfile{
                unit.uuid, unit.star, std::clamp(classification.positioning_role, 0, 4),
                frontline, backline,
                combat.attack_damage > 0.0 ? combat.attack_damage : stats.attack_damage,
                combat.attack_speed > 0.0 ? combat.attack_speed : stats.attack_speed,
                0.0,
                combat.max_hp > 0.0 ? combat.max_hp : stats.max_hp,
                combat.armor > 0.0 ? combat.armor : stats.armor,
                combat.magic_resist > 0.0 ? combat.magic_resist : stats.magic_resist,
                composition_fit,
                def->traits,
                preferred_traits
            });
        };
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            if (!player.board[slot]) continue;
            const auto row = slot / 7;
            append(*player.board[slot], row <= 1, row >= 2);
        }
        for (const auto& unit : player.bench) if (unit) append(*unit, false, false);
        return profiles;
    }

    const UnitInstance* item_target_unit(std::size_t player_index, std::size_t target_index) const {
        if (target_index < kBoardSlots) {
            const auto& unit = player_envs[player_index].board[target_index];
            return unit ? &*unit : nullptr;
        }
        const auto bench_index = target_index - kBoardSlots;
        if (bench_index >= kBenchSlots) return nullptr;
        const auto& unit = player_envs[player_index].bench[bench_index];
        return unit ? &*unit : nullptr;
    }

    UnitInstance* item_target_unit(std::size_t player_index, std::size_t target_index) {
        if (target_index < kBoardSlots) {
            auto& unit = player_envs[player_index].board[target_index];
            return unit ? &*unit : nullptr;
        }
        const auto bench_index = target_index - kBoardSlots;
        if (bench_index >= kBenchSlots) return nullptr;
        auto& unit = player_envs[player_index].bench[bench_index];
        return unit ? &*unit : nullptr;
    }

    void grant_round_pve_item_rewards(
        std::uint32_t current_round_number,
        std::vector<std::string>& events
    ) {
        if (!item_catalog || item_catalog->pve_loot_components.size() != 8 || current_round_number == 0)
            return;

        const auto current_stage = stage_for_round(current_round_number);
        const auto round_in_stage = current_round_number <= 4
            ? current_round_number
            : ((current_round_number - 5) % kRoundsPerStage) + 1;

        // Stages 1-4 resolve their weighted PvE package directly into
        // components. No orb entities or orb telemetry are created.
        const bool component_reward_round =
            (current_stage == 1 && current_round_number == 4) ||
            (current_stage >= 2 && current_stage <= 4 && round_in_stage == 7);

        // From stage 5 onward, the PvE boss reward is a direct completed item.
        const bool completed_item_reward_round =
            current_stage >= 5 && round_in_stage == 7;
        if (!component_reward_round && !completed_item_reward_round) return;

        std::vector<std::size_t> living;
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (player_envs[i].info.alive && player_envs[i].item_engine)
                living.push_back(i);
        }
        if (living.empty()) return;

        const auto mixed_seed = seed ^
            (episode_id * 0xD1B54A32D192ED03ULL) ^
            (static_cast<std::uint64_t>(current_round_number) << 16U) ^
            0x53455431385F4C54ULL;

        if (component_reward_round) {
            std::vector<std::string> component_ids;
            component_ids = item_catalog->pve_loot_components;

            // All players share the weighted component-count roll; component
            // identities are drawn independently from each player's pool.
            std::mt19937_64 outcome_rng(mixed_seed);
            const auto outcome = items::roll_set18_pve_loot(current_stage, outcome_rng);
            events.emplace_back(
                "PVE_COMPONENT_REWARD_ROLLED: stage=" + std::to_string(current_stage) +
                ", round=" + std::to_string(current_round_number) +
                ", components=" + std::to_string(outcome.components) +
                ", source=set18_weighted_table");

            for (const auto player_index : living) {
                auto& player = player_envs[player_index];
                auto& pool = player.pve_component_pool;
                if (current_stage == 1) {
                    if (pool.empty()) pool.initialize(component_ids);
                } else {
                    if (pool.empty()) pool.initialize(component_ids);
                    pool.add_stage_refresh(component_ids);
                }

                auto component_rng = std::mt19937_64(
                    mixed_seed ^ (static_cast<std::uint64_t>(player_index) *
                                  0x9E3779B97F4A7C15ULL));
                std::size_t granted_count = 0;
                for (unsigned drop = 0; drop < outcome.components && !pool.empty(); ++drop) {
                    const auto component_id = pool.draw(component_rng);
                    if (!component_id.empty() && player.item_engine->add_component(component_id))
                        ++granted_count;
                }
                if (granted_count > 0) {
                    events.emplace_back(
                        "COMPONENT_LOOT_GRANTED: player=" + std::to_string(player_index) +
                        ", stage=" + std::to_string(current_stage) +
                        ", count=" + std::to_string(granted_count) +
                        ", pool_remaining=" + std::to_string(pool.remaining()) +
                        ", source=set18_pve_component_pool");
                }
            }
            return;
        }

        std::vector<std::string> item_pool;
        item_pool.reserve(item_catalog->items.size());
        for (const auto& item : item_catalog->items)
            if (item.unit_equipable) item_pool.push_back(item.id);
        if (item_pool.empty()) return;

        for (const auto player_index : living) {
            auto& player = player_envs[player_index];
            auto loot_rng = std::mt19937_64(
                mixed_seed ^ (static_cast<std::uint64_t>(player_index) *
                              0x9E3779B97F4A7C15ULL));
            std::uniform_int_distribution<std::size_t> pick(0, item_pool.size() - 1);
            const auto& item_id = item_pool[pick(loot_rng)];
            if (player.item_engine->add_completed_item(item_id)) {
                events.emplace_back(
                    "COMPLETED_ITEM_GRANTED: player=" + std::to_string(player_index) +
                    ", stage=" + std::to_string(current_stage) +
                    ", item=" + item_id +
                    ", source=set18_pve_boss_reward");
            }
        }
    }
    void sync_unit_items_from_engine(std::size_t player_index, const std::string& uuid) {
        auto& player = player_envs[player_index];
        if (!player.item_engine || uuid.empty()) return;
        UnitInstance* instance = nullptr;
        for (auto& unit : player.board) if (unit && unit->uuid == uuid) { instance = &*unit; break; }
        if (!instance) for (auto& unit : player.bench) if (unit && unit->uuid == uuid) { instance = &*unit; break; }
        if (!instance) return;
        instance->items.clear();
        for (const auto& item_id : player.item_engine->equipped(uuid)) {
            const auto* definition = player.item_engine->find(item_id);
            if (definition) instance->items.push_back(items::to_combat_item(*definition));
        }
    }

    void refresh_masks(std::size_t player_index) {
        const auto state =
            build_decision_state(player_index);

        const auto batch =
            action_mask_engine.generate_masks(
                state,
                player_envs[player_index].anti_loop,
                false
            );

        // Contabiliza uma vez por geração de máscara; as consultas individuais
        // do anti-loop permanecem sem efeitos colaterais.
        player_envs[player_index].anti_loop.record_mask_diagnostics(
            batch.diagnostics
        );

        auto& current = player_envs[player_index].action_masks;
        current = PlayerActionMasks{};

        // Keep every legal action available. Reroll-vs-XP is learned
        // through strategy-aware rewards rather than hard action suppression.
        current.type_mask = batch.type_mask;
        current.shop_mask = batch.shop_mask;
        current.bench_source_mask =
            batch.bench_source_mask;
        current.board_target_mask =
            batch.board_target_mask;
        current.board_source_mask =
            batch.board_source_mask;
        for (std::size_t source = 0; source < kBoardSlots; ++source) {
            for (std::size_t target = 0; target < kBoardSlots; ++target) {
                current.board_move_target_masks[source * kBoardSlots + target] =
                    batch.board_move_target_masks[source][target];
            }
        }
        current.bench_move_source_mask =
            batch.bench_move_source_mask;
        for (std::size_t source = 0; source < kBenchSlots; ++source) {
            for (std::size_t target = 0; target < kBoardSlots; ++target) {
                current.bench_to_board_target_masks[source * kBoardSlots + target] =
                    batch.bench_to_board_target_masks[source][target];
            }
        }

        // Item masks are generated from the exact per-player ItemEngine state.
        auto& player = player_envs[player_index];
        if (player.item_engine) {
            const auto& inventory = player.item_engine->inventory();
            for (std::size_t i = 0; i < std::min<std::size_t>(9, inventory.size()); ++i)
                current.item_inventory_mask[i] = 1;
            for (std::size_t target = 0; target < kBoardSlots + kBenchSlots; ++target) {
                const auto* unit = item_target_unit(player_index, target);
                if (!unit || std::max(unit->items.size(), player.item_engine->equipped(unit->uuid).size()) >= items::ItemEngine::kMaxItemsPerUnit)
                    continue;
                current.item_target_mask[target] = 1;
            }
            const bool target_available = std::any_of(current.item_target_mask.begin(), current.item_target_mask.end(),
                [](std::uint8_t value) { return value == 1; });
            if (item_catalog) {
                for (std::size_t first = 0; first < std::min<std::size_t>(10, item_catalog->components.size()); ++first) {
                    for (std::size_t second = 0; second < std::min<std::size_t>(10, item_catalog->components.size()); ++second) {
                        if (!player.item_engine->can_craft(
                                item_catalog->components[first].first,
                                item_catalog->components[second].first)) continue;
                        current.item_component_pair_masks[first * 10 + second] = 1;
                        current.item_component_first_mask[first] = 1;
                    }
                }
            }
            const bool inventory_available = std::any_of(current.item_inventory_mask.begin(), current.item_inventory_mask.end(),
                [](std::uint8_t value) { return value == 1; });
            const bool recipe_available = std::any_of(current.item_component_pair_masks.begin(), current.item_component_pair_masks.end(),
                [](std::uint8_t value) { return value == 1; });
            current.type_mask[7] = inventory_available && target_available ? 1 : 0;
            current.type_mask[8] = recipe_available && target_available ? 1 : 0;
            // Selling a bench unit is legal even when it carries equipment.
            // The equipped items are returned to the shared item inventory as
            // part of the sale transition; do not reuse the move-source mask
            // to forbid selling equipped units.
            for (std::size_t shop_slot = 0; shop_slot < kShopSlots; ++shop_slot) {
                if (current.shop_mask[shop_slot] != 1 || !player.shop) continue;
                const auto* offer = player.shop->get_unit(static_cast<std::int32_t>(shop_slot));
                if (!offer) continue;
                // Keep upgrades legal even when matching copies carry items.
                // Merge transfers equipment and returns overflow to inventory.
            }
            if (std::none_of(current.shop_mask.begin(), current.shop_mask.end(),
                [](std::uint8_t value) { return value == 1; })) current.type_mask[0] = 0;

            // Opening an anvil suspends every other action until exactly one
            // offered option is selected. Reuse the existing item-choice head
            // to keep the six-component PPO action contract stable.
            if (const auto* anvil = player.item_engine->pending_anvil()) {
                current.type_mask.fill(0);
                current.type_mask[7] = 1;
                current.item_inventory_mask.fill(0);
                for (std::size_t option = 0;
                     option < std::min(kAnvilOptionCount, anvil->options.size()); ++option)
                    current.item_inventory_mask[option] = 1;
                current.item_target_mask.fill(0);
                current.item_target_mask[0] = 1; // degenerate target head: no extra choice
                current.item_component_first_mask.fill(0);
                current.item_component_pair_masks.fill(0);
            }

        }

        // Eliminated players receive the exact transport-safe PASS mask from
        // the Engine. The Trainer must not infer liveness and synthesize masks.
        if (!player.info.alive) {
            current = PlayerActionMasks{};
            current.type_mask[6] = 1;
            current.shop_mask[0] = 1;
            current.bench_source_mask[0] = 1;
            current.board_target_mask[0] = 1;
            current.board_source_mask[0] = 1;
            current.bench_move_source_mask[0] = 1;
            current.board_move_target_masks[0] = 1;
            current.bench_to_board_target_masks[0] = 1;
        }
        ++player.mask_generation;
        player.move_preflight.valid = false;
    }

    // ========================================================
    // INICIALIZAÇÃO
    // ========================================================

    void initialize_players() {
        alive_players =
            static_cast<std::int32_t>(kPlayersPerLobby);

        // RewardManager.py starts with previous_level = 1.
        // Initialize this on first construction as well as on reset.
        for (auto& player_env : player_envs) player_env.previous_reward_level = 1;
        round_actions.fill(0);
        round_finished.fill(false);
        previous_matchups.clear();
        last_combat_damage_events.clear();
        combat_damage_events_truncated = false;
        last_combat_attack_events.clear();
        combat_attack_events_truncated = false;
        last_combat_death_events.clear();
        combat_death_events_truncated = false;
        last_economy_resolution_events.clear();
        last_pvp_result_credit_events.clear();
        matchmaking_rng.seed(seed + episode_id);

        // Python creates one random cost-1 starter on each player's bench
        // before rolling that player's shop. Keep the same state transition
        // and pool accounting in the native lobby.
        std::mt19937_64 starting_rng(seed + episode_id);
        for (std::size_t i = 0;
             i < kPlayersPerLobby;
             ++i) {
            PlayerInfo player{};

            player.player_id =
                static_cast<std::int32_t>(i);

            player.hp = 100.0f;

            economy_engine.reset(player_envs[i].economy);

            player.gold = player_envs[i].economy.gold;
            player.level = player_envs[i].economy.level;
            player.xp = player_envs[i].economy.xp;

            player.alive = true;
            player.eliminated = false;

            player.wins = 0;
            player.losses = 0;

            player.placement = std::nullopt;
            player.opponent_id = std::nullopt;
            player.damage_taken = 0.0f;

            player_envs[i].info = player;

            player_envs[i].bench.fill(std::nullopt);
            player_envs[i].board.fill(std::nullopt);
            player_envs[i].pve_component_pool = items::Set18ComponentPool{};
            if (item_catalog) {
                std::vector<std::string> component_ids;
                component_ids.reserve(item_catalog->components.size());
                for (const auto& component : item_catalog->components) component_ids.push_back(component.first);
                if (!player_envs[i].item_engine)
                    player_envs[i].item_engine = std::make_unique<items::ItemEngine>(item_catalog->items, component_ids);
                else player_envs[i].item_engine->reset();
            } else {
                player_envs[i].item_engine.reset();
            }
            player_envs[i].board_move_age.fill(kActionMemoryHorizon);
            player_envs[i].actions_taken_this_round = 0;

            // Impede que o histórico de uma partida anterior
            // interfira no novo episódio.
            // Limpa o histórico da partida, preservando as métricas acumuladas.
            player_envs[i].anti_loop.reset();

            const auto starting_champion = pool->draw_by_cost(1, starting_rng);
            if (!starting_champion.has_value()) {
                throw std::runtime_error(
                    "UnitPool sem campeao de custo 1 para a unidade inicial.");
            }
            player_envs[i].bench[0] = unit_factory->create(*starting_champion);

            player_envs[i].shop = std::make_unique<ShopEngine>(
                *pool,
                *unit_factory,
                seed + static_cast<std::uint64_t>(i)
                    + episode_id
            );

            player_envs[i].shop->roll(player.level);

            player_envs[i].action_masks = make_default_masks();


            player_envs[i].anti_loop_metrics = AntiLoopMetrics{};

            register_position_state(i);
            refresh_masks(i);
        }
    }

    // ========================================================
    // OBSERVAÇÕES
    // ========================================================

    // PPO's observation tensor is now only a batch/device carrier.
    // All decision features come from the identity-bound semantic v6 snapshot.
    static constexpr std::size_t kSemanticObservationCarrierDim = 1;

    std::size_t observation_dim() const noexcept {
        return kSemanticObservationCarrierDim;
    }

    std::vector<float> build_observations() const {
        // Deliberately no positional board/global/item/anvil/candidate features.
        // Keeping one neutral scalar preserves the vector-environment batch
        // contract while policy inference is driven exclusively by semantic_state.
        return std::vector<float>(
            kPlayersPerLobby * kSemanticObservationCarrierDim, 0.0f);
    }

    // ========================================================
    // VALIDAÇÃO DE AÇÕES
    // ========================================================

    void validate_action(const PlayerAction& action) const {
        const auto type = action.values[0];
        if (type == 7) {
            if (action.values[1] < 0 || action.values[1] >= 9 ||
                action.values[2] < 0 || action.values[2] >= static_cast<std::int32_t>(kBoardSlots + kBenchSlots) ||
                action.values[3] != 0 || action.values[4] != 0 || action.values[5] != 0)
                throw std::invalid_argument("Argumentos fora dos limites para EQUIP_FROM_INVENTORY.");
            return;
        }
        if (type == 8) {
            if (action.values[1] < 0 || action.values[1] >= 10 ||
                action.values[2] < 0 || action.values[2] >= 10 ||
                action.values[3] < 0 || action.values[3] >= static_cast<std::int32_t>(kBoardSlots + kBenchSlots) ||
                action.values[4] != 0 || action.values[5] != 0)
                throw std::invalid_argument("Argumentos fora dos limites para CRAFT_AND_EQUIP.");
            return;
        }
        for (std::size_t i = 0;
             i < kActionComponents;
             ++i) {
            const std::int32_t value = action.values[i];

            if (value < 0 ||
                static_cast<std::size_t>(value) >=
                    kActionDims[i]) {
                throw std::invalid_argument(
                    "Componente de acao fora dos limites. "
                    "Dimensao: " + std::to_string(i) +
                    ", valor: " + std::to_string(value)
                );
            }
        }
    }

    // Preflight sem efeitos colaterais: valida a ação selecionada contra
    // o estado atual antes que qualquer jogador seja processado.
    bool action_mask_permitted(std::size_t player_id, const PlayerAction& action) const {
        if (player_id >= kPlayersPerLobby) return false;
        const auto& values = action.values;
        const auto type = values[0];
        if (type < 0 || static_cast<std::size_t>(type) >= player_envs[player_id].action_masks.type_mask.size())
            return false;
        const auto& masks = player_envs[player_id].action_masks;
        if (!masks.type_mask[static_cast<std::size_t>(type)]) return false;
        const auto in_range = [](std::int32_t value, std::size_t size) {
            return value >= 0 && static_cast<std::size_t>(value) < size;
        };
        switch (type) {
            case 0:
                return in_range(values[1], kShopSlots) && masks.shop_mask[values[1]];
            case 1:
            case 2:
            case 6:
                return true;
            case 3:
                return in_range(values[2], kBenchSlots) && in_range(values[3], kBoardSlots) &&
                    masks.bench_to_board_target_masks[static_cast<std::size_t>(values[2]) * kBoardSlots +
                        static_cast<std::size_t>(values[3])];
            case 4:
                return in_range(values[4], kBoardSlots) && in_range(values[5], kBoardSlots) &&
                    masks.board_move_target_masks[static_cast<std::size_t>(values[4]) * kBoardSlots +
                        static_cast<std::size_t>(values[5])];
            case 5:
                return in_range(values[2], kBenchSlots) && masks.bench_source_mask[values[2]];
            case 7: {
                if (!in_range(values[1], masks.item_inventory_mask.size())) return false;
                const auto* pending_anvil = player_envs[player_id].item_engine
                    ? player_envs[player_id].item_engine->pending_anvil() : nullptr;
                const auto target = pending_anvil ? 0 : values[2];
                return masks.item_inventory_mask[values[1]] && in_range(target, masks.item_target_mask.size()) &&
                    masks.item_target_mask[target];
            }
            case 8:
                return in_range(values[1], masks.item_component_first_mask.size()) &&
                    in_range(values[2], masks.item_component_first_mask.size()) &&
                    in_range(values[3], masks.item_target_mask.size()) &&
                    masks.item_component_pair_masks[static_cast<std::size_t>(values[1]) * masks.item_component_first_mask.size() +
                        static_cast<std::size_t>(values[2])] && masks.item_target_mask[values[3]];
            default:
                return false;
        }
    }

    void validate_action_against_masks(
        std::size_t player_index,
        const PlayerAction& action
    ) {
        auto& player = player_envs[player_index];
        player.move_preflight.valid = false;
        const auto& values = action.values;
        const auto type = static_cast<std::size_t>(values[0]);
        const auto& player_masks = player.action_masks;
        std::optional<decltype(build_decision_state(player_index))> movement_state;
        const auto& get_movement_state = [&]() -> const auto& {
            if (!movement_state) movement_state.emplace(build_decision_state(player_index));
            return *movement_state;
        };

        // A tentativa de implantar além do nível deve ser rejeitada com
        // penalidade mesmo quando MOVE_BENCH segue habilitado por existir
        // outra substituição válida no mesmo estado.
        if (type == 3) {
            const auto& state = get_movement_state();
            const auto source = static_cast<std::size_t>(values[2]);
            const auto target = static_cast<std::size_t>(values[3]);
            const auto occupied = static_cast<std::size_t>(
                std::count_if(
                    state.board.begin(),
                    state.board.end(),
                    [](const auto& unit) { return unit.has_value(); }
                )
            );
            if (
                source < state.bench.size()
                && target < state.board.size()
                && state.bench[source].has_value()
                && !state.board[target].has_value()
                && occupied >= static_cast<std::size_t>(state.economy.level)
            ) {
                player.move_preflight.action = values;
                player.move_preflight.mask_generation = player.mask_generation;
                player.move_preflight.allowed = false;
                player.move_preflight.capacity_violation = true;
                player.move_preflight.block_reason.clear();
                player.move_preflight.valid = true;
                return;
            }
        }

        // A ActionMaskEngine executa a validação estrutural e o AntiLoop
        // completo (incluindo estados já visitados). O resultado é reutilizado
        // pelo handler somente enquanto a geração das máscaras for a mesma.
        if (type == 3 || type == 4) {
            const auto& state = get_movement_state();
            std::string block_reason;
            const bool move_allowed = type == 3
                ? action_mask_engine.is_bench_to_board_move_allowed(
                    state, player.anti_loop, values[2], values[3], &block_reason)
                : action_mask_engine.is_board_move_allowed(
                    state, player.anti_loop, values[4], values[5], &block_reason);

            if (!move_allowed) {
                if (block_reason == "invalid") {
                    throw std::invalid_argument(
                        "Movimento invalido: origem vazia, destino ocupado "
                        "ou posicoes incompatíveis."
                    );
                }
                player.move_preflight.action = values;
                player.move_preflight.mask_generation = player.mask_generation;
                player.move_preflight.allowed = false;
                player.move_preflight.capacity_violation = false;
                player.move_preflight.block_reason = block_reason;
                player.move_preflight.valid = true;
                return;
            }

            player.move_preflight.action = values;
            player.move_preflight.mask_generation = player.mask_generation;
            player.move_preflight.allowed = true;
            player.move_preflight.capacity_violation = false;
            player.move_preflight.block_reason.clear();
            player.move_preflight.valid = true;
        }

        if (type >= player_masks.type_mask.size() || player_masks.type_mask[type] != 1) {
            throw std::invalid_argument(
                "Acao indisponivel para o estado atual do jogador "
                + std::to_string(player_index)
                + ". Tipo: " + std::to_string(type)
            );
        }

        if (type == 7) {
            const auto item_slot = static_cast<std::size_t>(values[1]);
            const auto target_slot = static_cast<std::size_t>(values[2]);
            if (player_masks.item_inventory_mask[item_slot] != 1 || player_masks.item_target_mask[target_slot] != 1)
                throw std::invalid_argument("Equipamento de item indisponivel para os indices selecionados.");
            return;
        }
        if (type == 8) {
            const auto first = static_cast<std::size_t>(values[1]);
            const auto second = static_cast<std::size_t>(values[2]);
            const auto target = static_cast<std::size_t>(values[3]);
            if (player_masks.item_component_first_mask[first] != 1 ||
                player_masks.item_component_pair_masks[first * 10 + second] != 1 ||
                player_masks.item_target_mask[target] != 1)
                throw std::invalid_argument("Receita/target invalido para CRAFT_AND_EQUIP.");
            return;
        }
        if (type == 0) {
            const auto slot = static_cast<std::size_t>(values[1]);
            if (player_masks.shop_mask[slot] != 1) {
                throw std::invalid_argument(
                    "Compra invalida: oferta indisponivel, ouro insuficiente "
                    "ou banco cheio."
                );
            }
            return;
        }

        if (type == 5) {
            const auto slot = static_cast<std::size_t>(values[2]);
            if (player_masks.bench_source_mask[slot] != 1) {
                throw std::invalid_argument(
                    "Venda invalida: o slot selecionado do banco esta vazio."
                );
            }
            return;
        }
    }

    // ========================================================
    // SINCRONIZAÇÃO DA ECONOMIA
    // ========================================================

    double board_power(std::size_t player_index) const {
        // sum(cost * star * 2.0) para as unidades no tabuleiro.
        double power = 0.0;
        for (const auto& unit : player_envs[player_index].board) {
            if (!unit) continue;
            const auto* def = catalog->find_by_id(unit->champion_internal_id);
            if (!def) continue;
            power += static_cast<double>(def->cost)
                * static_cast<double>(unit->star) * 2.0;
        }
        return power;
    }

    double synergy_score(std::size_t player_index) const {
        std::vector<strategy::ChampionTraitEntry> entries;
        entries.reserve(kBoardSlots);
        for (const auto& unit : player_envs[player_index].board) {
            if (!unit) continue;
            const auto* def = catalog->find_by_id(unit->champion_internal_id);
            if (!def) continue;
            auto traits = def->traits;
            for (const auto& item : unit->items) {
                if (!item.grants_trait.empty() &&
                    std::find(traits.begin(), traits.end(), item.grants_trait) == traits.end()) {
                    traits.push_back(item.grants_trait);
                }
            }
            entries.emplace_back(unit->champion_internal_id, std::move(traits));
        }
        // Keep the same unique-by-unit["id"] semantics as Python.
        const auto counts = strategy::count_unique_champion_traits(entries);
        double score = 0.0;
        for (const auto& [trait, count] : counts) {
            const auto milestones = trait_milestones.find(trait);
            if (milestones == trait_milestones.end()) continue;
            int reached = 0;
            for (const int milestone : milestones->second)
                if (count >= milestone) ++reached;
            if (reached > 0) score += static_cast<double>(reached);
            else if (std::any_of(milestones->second.begin(), milestones->second.end(),
                                 [count](int milestone) { return count == milestone - 1; }))
                score += 0.5; // progresso parcial, faltando uma unidade
        }
        return score;
    }

    std::uint64_t board_evaluation_signature(std::size_t player_index) const {
        const auto& env = player_envs[player_index];
        std::size_t hash = 0;
        const auto mix = [&hash](std::size_t value) {
            hash ^= value + static_cast<std::size_t>(0x9e3779b97f4a7c15ULL) +
                (hash << 6U) + (hash >> 2U);
        };
        const auto add_int = [&mix](std::int32_t value) {
            mix(std::hash<std::int32_t>{}(value));
        };
        const auto add_string = [&mix](const std::string& value) {
            mix(std::hash<std::string>{}(value));
        };
        const auto add_double = [&mix](double value) {
            mix(std::hash<double>{}(value));
        };
        const auto add_unit = [&](const std::optional<UnitInstance>& maybe_unit,
                                  bool include_equipment) {
            mix(maybe_unit.has_value() ? 1U : 0U);
            if (!maybe_unit) return;
            const auto& unit = *maybe_unit;
            add_int(unit.champion_internal_id);
            add_int(unit.star);
            add_string(unit.champion_id);
            if (!include_equipment) return;
            mix(unit.items.size());
            for (const auto& item : unit.items) {
                add_double(item.health);
                add_double(item.armor);
                add_double(item.magic_resist);
                add_double(item.attack_damage);
                add_double(item.attack_speed);
                add_double(item.ability_power);
                add_double(item.critical_strike_chance);
                add_string(item.grants_trait);
            }
        };

        // Position and occupancy are significant to tactical evaluation.
        for (const auto& unit : env.board) add_unit(unit, true);
        for (const auto& unit : env.bench) add_unit(unit, false);
        add_int(env.economy.level);

        // Cache identity follows the native active-composition owner. A missing
        // composition contributes an explicit empty identity, never legacy strategy state.
        const auto active_composition =
            composition_intelligence_players[player_index].active.current();
        if (active_composition) {
            add_string(active_composition->candidate.composition_id);
            mix(active_composition->version);
            add_int(active_composition->candidate.main_carry_id);
            for (const auto& unit : active_composition->candidate.units) {
                add_int(unit.champion_id);
                add_int(static_cast<std::int32_t>(unit.role));
                add_int(unit.core ? 1 : 0);
                add_int(unit.priority);
            }
            mix(active_composition->candidate.units.size());
        } else {
            add_string({});
            mix(0);
        }
        return static_cast<std::uint64_t>(hash);
    }

    strategy::BoardEvaluationResult board_evaluation(
        std::size_t player_index) const {
        auto& cached = board_evaluation_cache[player_index];
        const auto signature = board_evaluation_signature(player_index);
        if (cached.matches(signature))
            return cached.value();
        const auto result = board_evaluation_impl(player_index, nullptr);
        cached.store(signature, result);
        return result;
    }

    strategy::BoardEvaluationResult board_evaluation_without_unit(
        std::size_t player_index, const std::string& unit_uuid) const {
        if (unit_uuid.empty()) return {};
        return board_evaluation_impl(player_index, &unit_uuid);
    }

    strategy::BoardEvaluationResult board_evaluation_impl(
        std::size_t player_index, const std::string* excluded_uuid,
        bool include_strategy_context = true) const {
        // Viewer diagnostics may include the native planner's strategic context.
        // Board-quality reward deliberately disables it so this component cannot
        // become a proxy for Evaluator/planner agreement or duplicate issue #663.
        const auto active_composition =
            composition_intelligence_players[player_index].active.current();
        const auto classify_unit = [&](const UnitInstance& unit, const ChampionDefinition& def) {
            strategy::UnitCombatSignals signals;
            signals.base_role = def.combat_profile.role;
            signals.attack_range = def.stats.attack_range > 0.0 ? def.stats.attack_range : def.combat_profile.attack_range;
            signals.max_health = def.stats.max_hp; signals.armor = def.stats.armor;
            signals.magic_resist = def.stats.magic_resist; signals.attack_damage = def.stats.attack_damage;
            signals.attack_speed = def.stats.attack_speed; signals.ability_text = def.ability.description + " " + def.ability.name;

            for (const auto& item : unit.items) {
                signals.item_health += item.health; signals.item_armor += item.armor;
                signals.item_magic_resist += item.magic_resist; signals.item_attack_damage += item.attack_damage;
                signals.item_attack_speed += item.attack_speed; signals.item_ability_power += item.ability_power;
                signals.item_crit += item.critical_strike_chance;
            }
            return strategy::UnitCombatClassifier::classify(signals);
        };
        std::vector<int> board_roles(kBoardSlots, -1);
        std::vector<strategy::BoardUnitProfile> board_profiles(kBoardSlots);
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            const auto& unit = player_envs[player_index].board[slot];
            if (!unit || (excluded_uuid && unit->uuid == *excluded_uuid)) continue;
            const auto* def = catalog->find_by_id(unit->champion_internal_id);
            if (def) {
                board_roles[slot] = classify_unit(*unit, *def).positioning_role;
                auto& profile = board_profiles[slot];
                profile.champion_id = unit->champion_internal_id;
                profile.role = board_roles[slot];
                profile.star = unit->star;
                profile.cost = def->cost;
                profile.traits = def->traits;
                // Emblems and other trait-granting items are part of the
                // effective board identity for synergy and strategic fit.
                for (const auto& item : unit->items) {
                    if (!item.grants_trait.empty() &&
                        std::find(profile.traits.begin(), profile.traits.end(),
                                  item.grants_trait) == profile.traits.end())
                        profile.traits.push_back(item.grants_trait);
                }
            }
        }

        strategy::StrategicBoardContext strategic_context;
        // Keep level out of the board-quality potential: XP/level decisions
        // belong to the economic component (#662), not board quality (#661).
        // A fixed mature reference prevents a level-up alone from changing the
        // board score while stage weighting is handled by the reward contract.
        strategic_context.level = include_strategy_context
            ? player_envs[player_index].economy.level : 10;
        if (include_strategy_context)
            strategic_context.trait_milestones = trait_milestones;
        std::vector<int> main_carry_positions;
        std::int32_t native_main_carry_id = -1;
        if (include_strategy_context && active_composition) {
            const auto& candidate = active_composition->candidate;
            native_main_carry_id = candidate.main_carry_id;
            for (const auto& target : candidate.units) {
                if (target.champion_id < 0) continue;
                strategic_context.planned_unit_ids.push_back(target.champion_id);
                if (target.core)
                    strategic_context.core_unit_ids.push_back(target.champion_id);
                const auto* definition = catalog->find_by_id(target.champion_id);
                if (!definition) continue;
                for (const auto& trait : definition->traits) {
                    auto& traits = target.core
                        ? strategic_context.core_traits
                        : strategic_context.planned_traits;
                    if (std::find(traits.begin(), traits.end(), trait) == traits.end())
                        traits.push_back(trait);
                }
            }
        }
        // Only the explicitly owned native main-carry identity is marked as
        // main carry. Do not guess a replacement from legacy fit heuristics.
        if (include_strategy_context && native_main_carry_id >= 0) {
            for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
                const auto& unit = player_envs[player_index].board[slot];
                if (unit && (!excluded_uuid || unit->uuid != *excluded_uuid) &&
                    unit->champion_internal_id == native_main_carry_id &&
                    board_roles[slot] == PositioningEngine::carry) {
                    main_carry_positions.push_back(static_cast<int>(slot));
                    break;
                }
            }
        }

        std::vector<strategy::BenchUnitProfile> bench_profiles;
        if (include_strategy_context) {
            bench_profiles.reserve(kBenchSlots);
            for (const auto& unit : player_envs[player_index].bench) {
                if (!unit) continue;
                const auto* def = catalog->find_by_id(unit->champion_internal_id);
                if (!def) continue;
                bench_profiles.push_back({
                    classify_unit(*unit, *def).positioning_role,
                    unit->star
                });
            }
        }

        // Trait milestones contribute a bounded coherence diagnostic. The
        // separate synergy reward remains the primary active-trait signal.
        return strategy::BoardEvaluation::evaluate(
            board_roles, bench_profiles, 0.0, main_carry_positions,
            board_profiles, strategic_context);
    }

    // Reward potential built only from factual board composition, native
    // unit profiles, board geometry and active trait milestones. Strategic
    // planner fit/direction/core targets are intentionally excluded.
    double board_quality_score(std::size_t player_index) const {
        const auto evaluation = board_evaluation_impl(player_index, nullptr, false);
        const double synergy = synergy_score(player_index);
        return RewardManager::calculate_board_quality_score(
            evaluation.positional_score,
            evaluation.structural_score,
            synergy);
    }

    // Monotonic level-plus-progress coordinate. It preserves progress across
    // level-ups instead of making a successful level-up look like an XP regression.
    double economic_xp_progress(const PlayerEconomy& economy) const noexcept {
        const auto required = economy_engine.get_xp_to_next(economy);
        const double fraction = required > 0
            ? std::clamp(static_cast<double>(economy.xp) / required, 0.0, 1.0)
            : 0.0;
        return static_cast<double>(std::max(
            0, economy.level - EconomyEngine::STARTING_LEVEL)) + fraction;
    }

    // Native actionable shop opportunity: only affordable offers that advance
    // an already-owned copy toward its next star count. No strategic recommendation is consulted.
    double economic_shop_opportunity_score(
        std::size_t player_index, std::int32_t minimum_gold_reserve = 0
    ) const {
        if (player_index >= player_envs.size() || !catalog) return 0.0;
        const auto& player = player_envs[player_index];
        if (!player.shop) return 0.0;

        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>> owned;
        std::unordered_map<std::int32_t, std::int32_t> highest_star;
        const auto record_owned = [&](const auto& slot) {
            if (!slot || slot->champion_internal_id < 0 ||
                slot->star < 1 || slot->star > 3) return;
            auto& counts = owned[slot->champion_internal_id];
            ++counts[static_cast<std::size_t>(slot->star)];
            highest_star[slot->champion_internal_id] = std::max(
                highest_star[slot->champion_internal_id], slot->star);
        };
        for (const auto& unit : player.board) record_owned(unit);
        for (const auto& unit : player.bench) record_owned(unit);

        std::int32_t gold = player.economy.gold;
        std::int32_t free_bench_slots = static_cast<std::int32_t>(
            std::count_if(player.bench.begin(), player.bench.end(),
                [](const auto& unit) { return !unit.has_value(); }));
        double score = 0.0;
        for (const auto& offer : player.shop->offers()) {
            if (!offer || free_bench_slots <= 0) continue;
            const auto* definition = catalog->find_by_id(offer->champion_internal_id);
            if (!definition || definition->cost <= 0 ||
                definition->cost > gold - std::max(0, minimum_gold_reserve)) continue;
            const auto id = offer->champion_internal_id;
            const auto high = highest_star[id];
            if (high < 1 || high >= 3) continue;
            auto& counts = owned[id];
            const auto before = strategy::copies_toward_next_star(counts, high);
            // Simulate buying this affordable copy even when it is the first
            // or second of three needed to complete a higher-star merge.
            ++counts[1];
            const auto after = strategy::copies_toward_next_star(counts, high);
            const auto marginal = std::max(0, after - before);
            score += 0.5 * static_cast<double>(marginal);
            gold -= definition->cost;
            --free_bench_slots;
        }
        return std::clamp(score, 0.0, 1.0);
    }

    double economic_capacity_pressure(std::size_t player_index,
                                      std::int32_t board_count) const {
        if (player_index >= player_envs.size()) return 0.0;
        const auto& player = player_envs[player_index];
        if (board_count < player.economy.level) return 0.0;
        const bool reserve_on_bench = std::any_of(
            player.bench.begin(), player.bench.end(),
            [](const auto& unit) { return unit.has_value(); });
        const bool actionable_shop_reserve =
            economic_shop_opportunity_score(player_index) > 0.0;
        return reserve_on_bench || actionable_shop_reserve ? 1.0 : 0.0;
    }

    double positioning_score(std::size_t player_index) const {
        // Composition synergy has a separate reward component, so it is not
        // duplicated in this positioning/structure score.
        return board_evaluation(player_index).total_score;
    }

    double combat_reward(bool won, int damage_dealt, int damage_taken,
                         int enemy_alive, int own_alive) const {
        return RewardManager::calculate_native_combat_reward(
            won, damage_dealt, damage_taken, enemy_alive, own_alive, true).total;
    }

    template <typename Economy, typename Player, typename Shop, typename Pool, typename TraitMilestones>
    void refresh_native_strategic_runtime(
        std::size_t i, std::int32_t current_round,
        const Economy& economy, const Player& player, double board_power,
        const strategy::NativeCompositionGenerationResult& native_generation,
        const std::unordered_map<std::int32_t, strategy::NativeCompositionOwnedUnit>&
            strategic_native_owned,
        const std::vector<composition_intelligence::CompositionCandidate>&
            native_composition_candidates,
        const Shop& strategic_shop, const Pool& pool,
        const TraitMilestones& trait_milestones) {
        // Native strategic lifecycle is independent of the optional
        // Composition Intelligence diagnostics/Viewer pipeline. It consumes
        // the canonical per-player ActiveCompositionManager and live native
        // evidence without waiting for optional Viewer/diagnostic processing.
        strategic_refresh_failure_reasons[i].clear();
        strategic_pivot_generation_diagnostics[i] = "not_evaluated";
        if (strategic_runtimes[i]) {
            try {
                auto& native_runtime = *strategic_runtimes[i];
                auto& active_manager = composition_intelligence_players[i].active;
                const auto native_active = active_manager.current();
        
                if (native_active) {
                    const auto& last_identity =
                        strategic_external_active_identity[i];
                    const auto last_version =
                        strategic_external_active_version[i];
                    if (last_identity != native_active->candidate.composition_id ||
                        last_version != native_active->version) {
                        native_runtime.reset_machine();
                        strategic_external_active_identity[i] =
                            native_active->candidate.composition_id;
                        strategic_external_active_version[i] =
                            native_active->version;
                    }
                }
        
                const auto& tracked_active =
                    native_runtime.machine().active_composition();
                const auto* source_active = tracked_active
                    ? &*tracked_active : (native_active ? &*native_active : nullptr);
        
                // StrategicPlanner is the final initial-direction authority.
                // It evaluates only native candidate and owned-unit evidence.
                strategy::StrategicSharedContext planner_context;
                planner_context.player_id = static_cast<std::int32_t>(i);
                planner_context.round = static_cast<std::uint32_t>(current_round);
                planner_context.hp = static_cast<double>(player.hp);
                planner_context.gold = economy.gold;
                planner_context.level = economy.level;
                planner_context.board_power = board_power;
                planner_context.alive = player.alive;
                planner_context.current_direction_viable = false;
                planner_context.evidence.hp = true;
                planner_context.evidence.gold = true;
                planner_context.evidence.level = true;
                planner_context.evidence.board_power = true;
                planner_context.current_composition_direction =
                    strategic_planner_commitments[i].composition_direction;
                const bool opaque_active_direction = source_active &&
                    (planner_context.current_composition_direction ==
                         source_active->candidate.composition_id ||
                     planner_context.current_composition_direction.rfind(
                         "native-candidate-set:", 0) == 0 ||
                     planner_context.current_composition_direction.rfind(
                         "native:", 0) == 0);
                if (source_active &&
                    (planner_context.current_composition_direction.empty() ||
                     opaque_active_direction)) {
                    // Native candidate IDs are snapshot-scoped and may be
                    // retained after the generator advances. Resolve the
                    // semantic direction from the exact row when possible.
                    const auto active_generated = std::find_if(
                        native_generation.candidates.begin(),
                        native_generation.candidates.end(),
                        [&](const auto& generated) {
                            return generated.identity ==
                                source_active->candidate.composition_id;
                        });
                    if (active_generated != native_generation.candidates.end()) {
                        planner_context.current_composition_direction =
                            active_generated->direction;
                    } else {
                        // The immutable candidate identity carries the explicit
                        // semantic segment <candidate-set>:native:<direction>:<ids>.
                        // Recover only that segment, never the full identity.
                        const auto marker = source_active->candidate.composition_id.rfind(
                            "native:");
                        if (marker != std::string::npos) {
                            const auto begin = marker + std::string("native:").size();
                            const auto end = source_active->candidate.composition_id.find(
                                ':', begin);
                            if (end != std::string::npos && end > begin)
                                planner_context.current_composition_direction =
                                    source_active->candidate.composition_id.substr(
                                        begin, end - begin);
                        }
                    }
                    if (!planner_context.current_composition_direction.empty())
                        strategic_planner_commitments[i].composition_direction =
                            planner_context.current_composition_direction;
                }

                for (const auto& [champion_id, owned] : strategic_native_owned) {
                    const auto* definition = catalog->find_by_id(champion_id);
                    if (!definition) continue;
                    strategy::StrategicUnitCandidate unit;
                    unit.champion_id = champion_id;
                    unit.champion_key = definition->api_name;
                    unit.cost = definition->cost;
                    unit.star = owned.star;
                    unit.copies_owned = owned.copies;
                    unit.on_board = owned.on_board;
                    unit.on_bench = owned.on_bench;
                    unit.board_contribution = owned.board_contribution;
                    unit.item_fit = owned.item_fit;
                    unit.traits = definition->traits;
                    unit.copies_by_star = owned.copies_by_star;
                    planner_context.owned_units.push_back(std::move(unit));
                }

                for (const auto& generated : native_generation.candidates) {
                    const auto* definition = catalog->find_by_id(
                        generated.anchor_champion_id);
                    if (!definition) continue;
                    strategy::StrategicAnchorCandidate anchor;
                    anchor.unit.champion_id = generated.anchor_champion_id;
                    anchor.unit.champion_key = definition->api_name;
                    anchor.unit.cost = definition->cost;
                    anchor.unit.traits = definition->traits;
                    anchor.unit.is_core =
                        generated.anchor_champion_id == generated.main_carry_id;
                    anchor.unit.composition_fit = std::find(
                        generated.completed_traits.begin(),
                        generated.completed_traits.end(), generated.direction) !=
                            generated.completed_traits.end() ? 1.0 : 0.0;
                    const auto owned = strategic_native_owned.find(
                        generated.anchor_champion_id);
                    if (owned != strategic_native_owned.end()) {
                        anchor.unit.star = owned->second.star;
                        anchor.unit.copies_owned = owned->second.copies;
                        anchor.unit.on_board = owned->second.on_board;
                        anchor.unit.on_bench = owned->second.on_bench;
                        anchor.unit.board_contribution = owned->second.board_contribution;
                        anchor.unit.item_fit = owned->second.item_fit;
                        anchor.unit.copies_by_star = owned->second.copies_by_star;
                    }
                    anchor.target_composition_direction = generated.direction;
                    anchor.composition_identity = generated.identity;
                    anchor.candidate_unit_ids = generated.unit_ids;
                    anchor.main_carry_id = generated.main_carry_id;
                    anchor.candidate_traits = generated.completed_traits;
                    anchor.evidence = generated.evidence;
                    anchor.anchor_value = generated.score;
                    anchor.transition_cost = generated.transition_cost;
                    anchor.reusable_owned_units = generated.reusable_owned_units;
                    anchor.shop_available = generated.anchor_available_in_shop;
                    planner_context.anchor_candidates.push_back(std::move(anchor));
                    if (generated.direction == planner_context.current_composition_direction) {
                        planner_context.current_direction_viable = true;
                        planner_context.current_direction_score = generated.score;
                        planner_context.evidence.current_direction = true;
                        planner_context.current_core_traits = generated.completed_traits;
                    }
                }

                strategy::StrategicCycleInput native_input;
                native_input.evaluation_sequence = strategic_context_sequences[i] + 1;
                native_input.initial_composition_candidates = native_composition_candidates;
                if (!tracked_active && native_active)
                    native_input.active_composition = native_active;

                auto& discovery = native_input.exploration;
                discovery.round = static_cast<std::uint32_t>(current_round);
                discovery.gold_available = economy.gold;
                discovery.composition_defined = source_active != nullptr;
                discovery.active_composition_identity = source_active
                    ? source_active->candidate.composition_id : std::string{};
                discovery.previous_direction =
                    strategic_planner_commitments[i].composition_direction;
        
                std::map<std::int32_t, strategy::DirectionDiscoveryUnit> discovery_units;
                for (const auto& [champion_id, owned] : strategic_native_owned) {
                    const auto* definition = catalog->find_by_id(champion_id);
                    if (!definition) continue;
                    auto& unit = discovery_units[champion_id];
                    unit.champion_id = champion_id;
                    unit.cost = definition->cost;
                    unit.copies_owned = owned.copies;
                    unit.star = owned.star;
                    unit.copies_by_star = owned.copies_by_star;
                    unit.on_board = owned.on_board;
                    unit.on_bench = owned.on_bench;
                    unit.board_contribution = owned.board_contribution;
                    unit.traits = definition->traits;
                    unit.carry_potential = definition->combat_profile.is_carry;
                    unit.pool_remaining = pool ? pool->available(champion_id) : -1;
                }
                if (strategic_shop) {
                    for (const auto& offer : strategic_shop->offers()) {
                        if (!offer) continue;
                        const auto* definition = catalog->find_by_id(
                            offer->champion_internal_id);
                        if (!definition) continue;
                        auto& unit = discovery_units[definition->internal_id];
                        unit.champion_id = definition->internal_id;
                        unit.cost = definition->cost;
                        const auto owned = strategic_native_owned.find(
                            definition->internal_id);
                        unit.copies_owned = owned != strategic_native_owned.end()
                            ? owned->second.copies : 0;
                        unit.in_shop = true;
                        unit.traits = definition->traits;
                        unit.carry_potential = definition->combat_profile.is_carry;
                        unit.pool_remaining = pool
                            ? pool->available(definition->internal_id) : -1;
                    }
                }
                discovery.units.reserve(discovery_units.size());
                for (const auto& [id, unit] : discovery_units) {
                    (void)id;
                    discovery.units.push_back(unit);
                }
                for (const auto& [trait, milestones] : trait_milestones) {
                    if (milestones.empty()) continue;
                    const auto first = std::min_element(
                        milestones.begin(), milestones.end());
                    if (first != milestones.end() && *first > 0)
                        discovery.trait_thresholds.push_back({trait, *first});
                }

                // Discovery defines which directions have enough owned support
                // to be considered at initialization. StrategicPlanner remains
                // the final authority, but it must choose among those proposals
                // rather than selecting a shop-only trait that the state machine
                // cannot bind to an owned-evidence hypothesis.
                const auto discovery_result =
                    strategy::InitialStrategicDirectionDiscovery{}.evaluate(discovery);
                std::unordered_set<std::string> discoverable_directions;
                for (const auto& hypothesis : discovery_result.hypotheses)
                    discoverable_directions.insert(hypothesis.anchor.direction);
                if (planner_context.current_composition_direction.empty()) {
                    planner_context.anchor_candidates.erase(
                        std::remove_if(
                            planner_context.anchor_candidates.begin(),
                            planner_context.anchor_candidates.end(),
                            [&](const auto& candidate) {
                                return discoverable_directions.count(
                                    candidate.target_composition_direction) == 0;
                            }),
                        planner_context.anchor_candidates.end());
                }

                // Publish the exact alternatives produced from this strategic
                // evidence snapshot. They remain candidates, not planner-selected
                // actions or evaluator labels.
                {
                    nlohmann::json candidate_set = nlohmann::json::object();
                    candidate_set["schema_version"] = 1;
                    candidate_set["match_id"] = episode_id;
                    candidate_set["player_id"] = static_cast<std::int32_t>(i);
                    candidate_set["round"] = static_cast<std::uint32_t>(current_round);
                    candidate_set["source_sequence"] = strategic_context_sequences[i] + 1;
                    candidate_set["producer"] = "NativeStrategicCompositionGenerator";
                    candidate_set["valid"] = true;
                    candidate_set["has_options"] = !planner_context.anchor_candidates.empty();
                    candidate_set["options"] = nlohmann::json::array();
                    for (const auto& candidate : planner_context.anchor_candidates) {
                        const auto& unit = candidate.unit;
                        nlohmann::json option = nlohmann::json::object();
                        option["composition_identity"] = candidate.composition_identity;
                        option["direction"] = candidate.target_composition_direction;
                        option["candidate_unit_ids"] = candidate.candidate_unit_ids;
                        option["main_carry_id"] = candidate.main_carry_id;
                        option["traits"] = candidate.candidate_traits;
                        option["evidence"] = candidate.evidence;
                        option["anchor_value"] = candidate.anchor_value;
                        option["transition_cost"] = candidate.transition_cost;
                        option["contestation"] = candidate.contestation;
                        option["reusable_owned_units"] = candidate.reusable_owned_units;
                        option["shop_available"] = candidate.shop_available;
                        nlohmann::json anchor_unit = nlohmann::json::object();
                        anchor_unit["champion_id"] = unit.champion_id;
                        anchor_unit["champion_key"] = unit.champion_key;
                        anchor_unit["cost"] = unit.cost;
                        anchor_unit["star"] = unit.star;
                        anchor_unit["copies_owned"] = unit.copies_owned;
                        anchor_unit["on_board"] = unit.on_board;
                        anchor_unit["on_bench"] = unit.on_bench;
                        anchor_unit["is_core"] = unit.is_core;
                        anchor_unit["board_contribution"] = unit.board_contribution;
                        anchor_unit["board_contribution_available"] = unit.board_contribution_available;
                        anchor_unit["composition_fit"] = unit.composition_fit;
                        anchor_unit["item_fit"] = unit.item_fit;
                        anchor_unit["item_fit_available"] = unit.item_fit_available;
                        anchor_unit["item_fit_source"] = unit.item_fit_source;
                        anchor_unit["item_fit_uncertainty"] = unit.item_fit_uncertainty;
                        anchor_unit["traits"] = unit.traits;
                        anchor_unit["copies_by_star"] = nlohmann::json::array({
                            unit.copies_by_star[0], unit.copies_by_star[1],
                            unit.copies_by_star[2], unit.copies_by_star[3]
                        });
                        option["anchor_unit"] = std::move(anchor_unit);
                        candidate_set["options"].push_back(std::move(option));
                    }
                    composition_intelligence_players[i].composition_candidate_set =
                        std::move(candidate_set);
                }

                auto planner_commitment = strategic_planner_commitments[i];
                if (planner_commitment.composition_direction.empty() && source_active &&
                    !planner_context.current_composition_direction.empty()) {
                    // Composition Intelligence may publish the native candidate
                    // before the strategic runtime's first refresh. Bind the
                    // planner's committed direction from that exact native
                    // candidate before constructing its composition-bound anchor.
                    planner_commitment.composition_direction =
                        planner_context.current_composition_direction;
                    strategic_planner_commitments[i].composition_direction =
                        planner_context.current_composition_direction;
                }
                strategy::StrategicPlanDecision planner_decision;
                const bool pending_initial_direction = !source_active &&
                    !strategic_planner_commitments[i].composition_direction.empty();
                if (pending_initial_direction) {
                    // Persist the first evidence-backed direction until the
                    // canonical ActiveCompositionManager publishes its owner.
                    // Re-running InitialSelection on every action discarded the
                    // local StrategicCommitment copy and made the target appear
                    // to change with each transient shop/board snapshot.
                    planner_decision.composition_decision =
                        strategy::CompositionDecision::Keep;
                    planner_decision.reason = strategy::StrategicReason::AnchorOpportunity;
                    planner_decision.target_composition_direction =
                        strategic_planner_commitments[i].composition_direction;
                    planner_decision.confidence =
                        strategic_planner_commitments[i].confidence;
                    planner_decision.decision_path_reason =
                        "pending_initial_direction_preserved_until_native_composition";
                } else if (planner_context.current_composition_direction.empty()) {
                    planner_decision =
                        strategy::StrategicPlanner{}.evaluate(planner_context, planner_commitment);
                    // StrategicPlanner mutates its commitment by reference. Keep
                    // that selection in the per-player Engine-owned state; the
                    // previous local copy was discarded at the end of this refresh.
                    if (!planner_commitment.composition_direction.empty())
                        strategic_planner_commitments[i] = planner_commitment;
                } else {
                    planner_decision.target_composition_direction =
                        planner_context.current_composition_direction;
                }
                native_input.selected_initial_direction =
                    planner_decision.target_composition_direction;

                // Build a pivot proposal from the same native candidate set and
                // physical evidence used by initial direction discovery. The
                // source direction/version always comes from the already-active
                // native owner; this producer never publishes a composition.
                const auto& active_direction_anchor =
                    native_runtime.machine().anchors().direction_anchor;
                std::string pivot_generation_diagnostic = "source_active_missing";
                if (source_active) {
                    if (!active_direction_anchor.is_valid()) {
                        pivot_generation_diagnostic = "direction_anchor_invalid";
                    } else if (!active_direction_anchor.composition_bound) {
                        pivot_generation_diagnostic = "direction_anchor_not_composition_bound";
                    } else if (active_direction_anchor.composition_identity !=
                               source_active->candidate.composition_id) {
                        pivot_generation_diagnostic = "direction_anchor_identity_mismatch";
                    } else if (active_direction_anchor.composition_version !=
                               source_active->version) {
                        pivot_generation_diagnostic = "direction_anchor_version_mismatch";
                    } else {
                        pivot_generation_diagnostic = "no_alternative_generated_direction";
                    }
                }
                if (source_active && active_direction_anchor.is_valid() &&
                    active_direction_anchor.composition_bound &&
                    active_direction_anchor.composition_identity ==
                        source_active->candidate.composition_id &&
                    active_direction_anchor.composition_version ==
                        source_active->version) {
                    double best_feasible_pivot_score = -1.0;
                    std::optional<strategy::StrategicPivotAnchorCandidate>
                        best_pivot_candidate;
                    std::optional<composition_intelligence::CompositionCandidate>
                        best_pivot_destination;
                    std::optional<strategy::PivotFeasibilityInput>
                        best_pivot_feasibility;
                    for (const auto& generated : native_generation.candidates) {
                        if (generated.direction.empty() ||
                            generated.direction == active_direction_anchor.direction ||
                            generated.main_carry_id < 0 ||
                            generated.unit_ids.empty()) {
                            continue;
                        }
                        pivot_generation_diagnostic =
                            "alternative_direction:" + generated.direction;
                        const auto destination_it = std::find_if(
                            native_composition_candidates.begin(),
                            native_composition_candidates.end(),
                            [&](const auto& candidate) {
                                return candidate.composition_id == generated.identity &&
                                    candidate.source ==
                                        composition_intelligence::CompositionSource::Native;
                            });
                        if (destination_it == native_composition_candidates.end()) {
                            pivot_generation_diagnostic =
                                "destination_candidate_missing:" + generated.identity;
                            continue;
                        }
                        if (destination_it->units.empty() ||
                            destination_it->main_carry_id != generated.main_carry_id) {
                            pivot_generation_diagnostic =
                                "destination_candidate_contract_mismatch:" + generated.identity;
                            continue;
                        }

                        // Materialize a mutable value snapshot before normalizing the
                        // destination contract. The candidate collection is read-only
                        // at this point in the engine refresh.
                        auto destination_candidate = *destination_it;
                        destination_candidate.target_board_size =
                            destination_candidate.units.size();
                        if (destination_candidate.set_id.empty() && source_active)
                            destination_candidate.set_id = source_active->candidate.set_id;

                        strategy::StrategicPivotAnchorCandidate pivot;
                        pivot.target_direction = generated.direction;
                        pivot.target_composition_identity = destination_candidate.composition_id;
                        pivot.source_direction_anchor_identity =
                            active_direction_anchor.identity;
                        pivot.source_composition_version =
                            active_direction_anchor.composition_version;
                        pivot.reference_unit_ids = generated.unit_ids;
                        std::sort(pivot.reference_unit_ids.begin(),
                                  pivot.reference_unit_ids.end());
                        pivot.reference_unit_ids.erase(
                            std::unique(pivot.reference_unit_ids.begin(),
                                        pivot.reference_unit_ids.end()),
                            pivot.reference_unit_ids.end());
                        // Candidate identity is stable across snapshots so the
                        // coordinator can accumulate consecutive evidence. The
                        // destination identity remains snapshot-scoped.
                        pivot.identity = "native-pivot:" + generated.direction;
                        for (const auto id : pivot.reference_unit_ids)
                            pivot.identity += ":" + std::to_string(id);
                        pivot.lifecycle = strategy::StrategicAnchorLifecycle::Proposed;
                        pivot.reason = "native_candidate_from_live_owned_shop_and_pool_facts";

                        strategy::PivotFeasibilityInput feasibility;
                        feasibility.candidate_composition_identity =
                            destination_candidate.composition_id;
                        feasibility.source_direction_anchor_identity =
                            active_direction_anchor.identity;
                        feasibility.source_composition_version =
                            active_direction_anchor.composition_version;
                        feasibility.gold_available = economy.gold;

                        std::unordered_map<std::int32_t, std::int32_t> shop_copies;
                        if (strategic_shop) {
                            for (const auto& offer : strategic_shop->offers()) {
                                if (offer)
                                    ++shop_copies[offer->champion_internal_id];
                            }
                        }
                        feasibility.required_units.reserve(destination_candidate.units.size());
                        feasibility.observed_units.reserve(destination_candidate.units.size());
                        for (const auto& destination_unit : destination_candidate.units) {
                            const auto* definition = catalog->find_by_id(
                                destination_unit.champion_id);
                            if (!definition) {
                                continue;
                            }
                            const bool is_carry =
                                destination_unit.champion_id == destination_candidate.main_carry_id;
                            strategy::PivotRequiredUnit required;
                            required.champion_id = destination_unit.champion_id;
                            required.cost = definition->cost;
                            required.core = destination_unit.core;
                            required.carry = is_carry;
                            required.traits = definition->traits;
                            feasibility.required_units.push_back(std::move(required));

                            strategy::PivotObservedUnit observed;
                            observed.champion_id = destination_unit.champion_id;
                            observed.star = 1;
                            const auto owned = strategic_native_owned.find(
                                destination_unit.champion_id);
                            if (owned != strategic_native_owned.end()) {
                                observed.owned_copies = owned->second.copies;
                                observed.star = owned->second.star;
                                observed.copies_by_star = owned->second.copies_by_star;
                                observed.physical_tier_counts_available = true;
                            } else {
                            }
                            observed.shop_copies =
                                shop_copies[destination_unit.champion_id];
                            observed.pool_remaining = pool
                                ? pool->available(destination_unit.champion_id) : -1;
                            feasibility.observed_units.push_back(std::move(observed));
                        }
                        for (const auto& trait : generated.completed_traits) {
                            const auto threshold = trait_milestones.find(trait);
                            if (threshold == trait_milestones.end() ||
                                threshold->second.empty()) {
                                continue;
                            }
                            const auto minimum = *std::min_element(
                                threshold->second.begin(), threshold->second.end());
                            if (minimum > 0)
                                feasibility.required_traits.push_back({trait, minimum});
                        }

                        if (feasibility.required_units.size() !=
                            destination_candidate.units.size()) {
                            pivot_generation_diagnostic =
                                "required_unit_evidence_incomplete:" + generated.identity;
                            continue;
                        }

                        // Price the first required copy of every unowned target
                        // unit from the live catalog. Shop/pool evidence above decides
                        // reachability; it never turns an unknown unit into free gold.
                        double direct_acquisition_cost = 0.0;
                        for (const auto& required : feasibility.required_units) {
                            const auto owned = strategic_native_owned.find(required.champion_id);
                            if (owned == strategic_native_owned.end() || owned->second.copies <= 0)
                                direct_acquisition_cost += required.cost;
                        }
                        const auto spend_after_acquisition = std::max(
                            0, economy.gold - static_cast<std::int32_t>(
                                std::ceil(direct_acquisition_cost)));
                        const double lost_interest = std::max(0,
                            economy_engine.get_interest(economy.gold) -
                            economy_engine.get_interest(spend_after_acquisition));
                        feasibility.protected_gold_floor = 0;
                        feasibility.transition_economic_cost =
                            direct_acquisition_cost + lost_interest;

                        // Evaluate every alternative from this exact native
                        // snapshot before selecting one. The first generated
                        // direction is not necessarily reachable; prefer the
                        // highest-scoring candidate that passes all feasibility
                        // gates instead of allowing one infeasible candidate to
                        // hide a viable alternative behind it.
                        const auto preliminary =
                            strategy::PivotFeasibilityEvaluator{}.evaluate(feasibility);
                        if (preliminary.status !=
                            strategy::PivotFeasibilityStatus::Viable) {
                            pivot_generation_diagnostic =
                                "candidate_infeasible:" + generated.direction +
                                ";reason=" + preliminary.reason +
                                ";score=" + std::to_string(preliminary.score);
                            for (const auto& blocker : preliminary.blockers)
                                pivot_generation_diagnostic += ";blocker=" + blocker;
                            for (const auto& missing : preliminary.missing_data)
                                pivot_generation_diagnostic += ";missing=" + missing;
                            continue;
                        }
                        if (preliminary.score <= best_feasible_pivot_score)
                            continue;
                        best_feasible_pivot_score = preliminary.score;
                        best_pivot_candidate = std::move(pivot);
                        best_pivot_destination = destination_candidate;
                        best_pivot_feasibility = std::move(feasibility);
                        pivot_generation_diagnostic =
                            "best_feasible_candidate:" + generated.direction +
                            ";score=" + std::to_string(preliminary.score);
                    }
                    if (best_pivot_candidate && best_pivot_destination &&
                        best_pivot_feasibility) {
                        const auto selected_direction =
                            best_pivot_candidate->target_direction;
                        native_input.pivot_candidate = std::move(best_pivot_candidate);
                        native_input.pivot_destination = std::move(best_pivot_destination);
                        native_input.pivot_feasibility = std::move(best_pivot_feasibility);
                        pivot_generation_diagnostic =
                            "pivot_input_built:" + selected_direction +
                            ";preliminary_score=" +
                            std::to_string(best_feasible_pivot_score) +
                            ";source_version=" +
                            std::to_string(native_input.pivot_candidate->source_composition_version);
                    }
                }

                const strategy::StrategicCycleAuditContext native_audit_context{
                    episode_id, static_cast<std::int32_t>(i),
                    static_cast<std::uint32_t>(current_round)
                };
                const auto native_result =
                    native_runtime.refresh(native_audit_context, native_input);
                if (native_result.diagnostics.pivot_feasibility) {
                    const auto& evaluated = *native_result.diagnostics.pivot_feasibility;
                    pivot_generation_diagnostic +=
                        ";feasibility_status=" +
                        std::to_string(static_cast<int>(evaluated.status)) +
                        ";feasibility_reason=" + evaluated.reason +
                        ";feasibility_score=" + std::to_string(evaluated.score);
                    for (const auto& blocker : evaluated.blockers)
                        pivot_generation_diagnostic += ";blocker=" + blocker;
                    for (const auto& missing : evaluated.missing_data)
                        pivot_generation_diagnostic += ";missing=" + missing;
                }
                if (native_result.anchors.pivot_candidate.is_valid()) {
                    pivot_generation_diagnostic += ";pivot_published";
                } else if (native_input.pivot_candidate) {
                    const bool pivot_committed =
                        native_result.diagnostics.pivot_confirmation &&
                        native_result.diagnostics.pivot_confirmation->status ==
                            strategy::PivotConfirmationStatus::Confirmed;
                    if (pivot_committed) {
                        // Confirmation atomically publishes the destination and
                        // clears the transient candidate from the canonical snapshot.
                        // Do not misreport that successful promotion as rejection.
                        pivot_generation_diagnostic += ";pivot_committed_atomically";
                    } else {
                        pivot_generation_diagnostic += ";runtime_rejected:" +
                            native_result.diagnostics.transition_reason;
                    }
                }
                strategic_pivot_generation_diagnostics[i] =
                    std::move(pivot_generation_diagnostic);
                if (native_result.diagnostics.transition_reason ==
                    "native_strategic_cycle_exception_contained") {
                    // UnifiedStrategicRuntime contains its own exceptions
                    // to protect the game loop. Preserve that failure signal in
                    // the owner snapshot instead of presenting it as a healthy refresh.
                    strategic_refresh_failure_reasons[i] =
                        "native_strategic_refresh_exception_contained";
                }
                if ((native_result.active_composition || active_manager.current()) &&
                    strategic_planner_commitments[i].composition_direction.empty() &&
                    !planner_commitment.composition_direction.empty()) {
                    strategic_planner_commitments[i].composition_direction =
                        planner_commitment.composition_direction;
                    strategic_planner_commitments[i].selected_round =
                        planner_commitment.selected_round;
                    strategic_planner_commitments[i].selection_reason =
                        planner_commitment.selection_reason;
                    strategic_planner_commitments[i].confidence =
                        planner_commitment.confidence;
                }
                if (const auto& committed = active_manager.current()) {
                    strategic_external_active_identity[i] =
                        committed->candidate.composition_id;
                    strategic_external_active_version[i] =
                        committed->version;
                }
                (void)native_result;
            } catch (const std::exception& error) {
                strategic_refresh_failure_reasons[i] =
                    std::string("native_strategic_refresh_exception: ") + error.what();
            } catch (...) {
                strategic_refresh_failure_reasons[i] =
                    "native_strategic_refresh_exception: unknown";
            }
        }
    }

    struct NativeCompositionRefresh {
        strategy::NativeCompositionGenerationResult generation;
        std::unordered_map<std::int32_t, strategy::NativeCompositionOwnedUnit> owned;
        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>> physical_star_counts_by_unit;
    };

    // Native candidate generation is an owner refresh boundary of its own.
    // It consumes only live engine facts and publishes one versioned candidate
    // set reused by direction discovery, active composition and lineup planning.
    NativeCompositionRefresh refresh_native_composition_candidates(
        std::size_t i, std::int32_t current_round
    ) {
        const auto& economy = player_envs[i].economy;
        // Native strategic evidence is generated directly from live engine facts
        // before native direction, composition and economic context are evaluated.
        // The same candidate snapshot is reused by the strategic runtime and CI.
        composition_intelligence_native_candidates[i].clear();
        composition_intelligence_native_diagnostics[i].clear();

        // Generate once from raw facts and reuse the same candidate set for
        // native direction discovery, composition ownership and lineup planning.
        strategy::NativeCompositionGenerationResult strategic_native_generation;
        std::unordered_map<std::int32_t, strategy::NativeCompositionOwnedUnit>
            strategic_native_owned;
        // One physical tier-count producer feeds native composition, priorities and pivot.
        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>>
            physical_star_counts_by_unit;
        {
            strategy::NativeCompositionGenerationInput native_input;
            native_input.match_id = episode_id;
            native_input.player_id = static_cast<std::int32_t>(i);
            native_input.round = static_cast<std::uint32_t>(current_round);
            if (strategic_context_sequences[i] ==
                std::numeric_limits<std::uint64_t>::max()) {
                throw std::overflow_error("strategic_candidate_sequence_overflow");
            }
            // The evidence context below increments this exact per-player
            // sequence once in the same decision cycle.
            native_input.sequence = strategic_context_sequences[i] + 1;
            native_input.level = economy.level;
            native_input.gold = economy.gold;
            // Native composition is the full endgame target. The live board
            // capacity is enforced by LineupPlanner, which records unowned and
            // capacity-deferred targets separately.
            native_input.target_slots = std::clamp(std::max(8, economy.level), 1, 10);
            native_input.maximum_candidates = 8;
            if (native_composition_catalog.empty()) {
                native_composition_catalog.reserve(catalog->all().size());
                for (const auto& definition : catalog->all()) {
                    native_composition_catalog.push_back({
                        definition.internal_id, definition.api_name, definition.cost,
                        definition.traits, definition.combat_profile.is_carry,
                        definition.combat_profile.frontline ||
                            definition.combat_profile.is_tank,
                        definition.combat_profile.is_support
                    });
                }
            }
            native_input.catalog_ref = &native_composition_catalog;
            // Item compatibility is measured from the equipped item IDs and
            // the same champion combat/profile snapshot used by item planning.
            // No-item units and unsupported catalog entries remain unavailable.
            std::unordered_map<std::string, items::UnitProfile> native_item_profiles;
            for (auto& profile : semantic_item_unit_profiles(i))
                native_item_profiles.emplace(profile.uuid, std::move(profile));
            auto& native_item_fit_cache = strategic_item_fit_caches[i];
            if (!native_item_fit_cache ||
                !native_item_fit_cache->uses(player_envs[i].item_engine.get())) {
                native_item_fit_cache = std::make_unique<items::ItemFitCache>(
                    player_envs[i].item_engine.get());
            }
            std::unordered_map<std::int32_t, double> native_item_fit_totals;
            std::unordered_map<std::int32_t, std::int32_t> native_item_fit_unit_counts;
            std::unordered_set<std::int32_t> native_item_fit_invalid;
            const auto append_native_owned = [&](const UnitInstance& unit,
                                                  bool on_board) {
                const auto* definition = catalog->find_by_id(
                    unit.champion_internal_id);
                if (!definition) return;
                auto& observed = strategic_native_owned[definition->internal_id];
                observed.champion_id = definition->internal_id;
                observed.star = std::max(observed.star, unit.star);
                auto& physical_tiers = physical_star_counts_by_unit[definition->internal_id];
                ++physical_tiers[static_cast<std::size_t>(std::clamp(unit.star, 1, 3))];
                observed.copies_by_star = physical_tiers;
                observed.on_board = observed.on_board || on_board;
                observed.on_bench = observed.on_bench || !on_board;
                // Start unavailable; a recent, same-episode UUID-attributed
                // board-unit damage-share observation is joined after roster collection.
                observed.board_contribution = 0.0;
                observed.board_contribution_available = false;
                observed.item_fit = 0.0;
                observed.item_fit_available = false;
                if (unit.items.empty()) return;
                const auto profile = native_item_profiles.find(unit.uuid);
                if (profile == native_item_profiles.end() || unit.uuid.empty()) {
                    native_item_fit_invalid.insert(definition->internal_id);
                    return;
                }
                double item_fit_total = 0.0;
                std::size_t item_count = 0;
                for (const auto& item : unit.items) {
                    if (item.api_name.empty()) {
                        native_item_fit_invalid.insert(definition->internal_id);
                        return;
                    }
                    const double fit = native_item_fit_cache->get(item.api_name, profile->second);
                    if (!std::isfinite(fit) || fit < 0.0) {
                        native_item_fit_invalid.insert(definition->internal_id);
                        return;
                    }
                    item_fit_total += std::clamp(fit / 50.0, 0.0, 1.0);
                    ++item_count;
                }
                if (item_count == 0) return;
                native_item_fit_totals[definition->internal_id] +=
                    item_fit_total / static_cast<double>(item_count);
                ++native_item_fit_unit_counts[definition->internal_id];
            };
            for (const auto& unit : player_envs[i].board)
                if (unit) append_native_owned(*unit, true);
            for (const auto& unit : player_envs[i].bench)
                if (unit) append_native_owned(*unit, false);
            for (auto& [id, observed] : strategic_native_owned) {
                if (!observed.on_board) continue;
                const auto measured = strategic_board_contribution_evidence[i].find(id);
                if (measured == strategic_board_contribution_evidence[i].end()) continue;
                const auto& evidence = measured->second;
                const bool same_match = evidence.available && evidence.match_id == episode_id;
                const bool recent = current_round >= static_cast<std::int32_t>(evidence.round) &&
                    current_round - static_cast<std::int32_t>(evidence.round) <= 1;
                if (same_match && recent && std::isfinite(evidence.damage_share) &&
                    evidence.damage_share >= 0.0 && evidence.damage_share <= 1.0) {
                    observed.board_contribution = evidence.damage_share;
                    observed.board_contribution_available = true;
                }
            }
            for (auto& [id, observed] : strategic_native_owned) {
                observed.copies = strategy::owned_star_equivalent_copies(observed.copies_by_star);
                const auto fit_count = native_item_fit_unit_counts.find(id);
                if (fit_count != native_item_fit_unit_counts.end() &&
                    fit_count->second > 0 && !native_item_fit_invalid.count(id)) {
                    observed.item_fit = std::clamp(
                        native_item_fit_totals[id] / fit_count->second, 0.0, 1.0);
                    observed.item_fit_available = true;
                    observed.item_fit_source =
                        "native_item_engine.equipped_items_vs_unit_profile.v1";
                    // ItemEngine is a catalog/profile heuristic, not a calibrated
                    // combat outcome. Preserve that uncertainty in downstream scores.
                    observed.item_fit_uncertainty = 0.35;
                }
                native_input.owned.push_back(observed);
                native_input.currently_owned_unit_ids.push_back(id);
            }
            const auto& native_shop = player_envs[i].shop;
            if (native_shop) {
                for (const auto& offer : native_shop->offers())
                    if (offer) native_input.shop_ids.insert(
                        offer->champion_internal_id);
            }
            if (pool) {
                for (const auto& definition : catalog->all())
                    native_input.pool_remaining[definition.internal_id] =
                        pool->available(definition.internal_id);
            }
            for (const auto& [trait, milestones] : trait_milestones) {
                if (!milestones.empty()) {
                    native_input.trait_thresholds.push_back({
                        trait, *std::min_element(milestones.begin(), milestones.end())
                    });
                }
            }
            strategic_native_generation =
                strategy::NativeStrategicCompositionGenerator{}.generate(native_input);

        }

        if (composition_intelligence_enabled && composition_diagnostics_enabled) {
            auto& source_diagnostics = composition_intelligence_native_diagnostics[i];
            source_diagnostics.clear();
            source_diagnostics.push_back(strategic_native_generation.reason);
        }
        for (const auto& generated : strategic_native_generation.candidates) {
                composition_intelligence::CompositionCandidate candidate;
                candidate.composition_id = generated.identity;
                candidate.candidate_set_id = generated.candidate_set_id;
                candidate.producer_id = generated.producer_id;
                candidate.source_match_id = generated.match_id;
                candidate.source_player_id = generated.player_id;
                candidate.source_round = generated.round;
                candidate.source_sequence = generated.source_sequence;
                candidate.source = composition_intelligence::CompositionSource::Native;
                candidate.source_reference = "native-strategic-composition-generator";
                candidate.source_score = generated.score;
                candidate.main_carry_id = generated.main_carry_id;
                candidate.target_board_size = generated.unit_ids.size();
                if (!generated.unit_ids.empty()) {
                    const auto* first = catalog->find_by_id(generated.unit_ids.front());
                    if (first) candidate.set_id =
                        composition_intelligence::composition_champion_set(
                            first->api_name, first->character_name);
                }
                for (std::size_t unit_index = 0;
                     unit_index < generated.unit_ids.size(); ++unit_index) {
                    const auto id = generated.unit_ids[unit_index];
                    const auto* definition = catalog->find_by_id(id);
                    if (!definition) continue;
                    composition_intelligence::CompositionUnit unit;
                    unit.champion_id = id;
                    unit.core = id == generated.main_carry_id;
                    unit.priority = static_cast<int>(generated.unit_ids.size() -
                        unit_index);
                    if (id == generated.main_carry_id) {
                        unit.role = composition_intelligence::UnitRole::MainCarry;
                    } else if (definition->combat_profile.frontline ||
                               definition->combat_profile.is_tank) {
                        unit.role = composition_intelligence::UnitRole::Frontline;
                    } else if (definition->combat_profile.is_carry) {
                        unit.role = composition_intelligence::UnitRole::SecondaryCarry;
                    } else if (definition->combat_profile.is_support) {
                        unit.role = composition_intelligence::UnitRole::Support;
                    } else {
                        unit.role = composition_intelligence::UnitRole::Flex;
                    }
                    candidate.units.push_back(std::move(unit));
                }
                if (!candidate.units.empty())
                    composition_intelligence_native_candidates[i].push_back(
                        std::move(candidate));
            }



        return {
            std::move(strategic_native_generation),
            std::move(strategic_native_owned),
            std::move(physical_star_counts_by_unit)
        };
    }

    void refresh_native_strategic_state(std::size_t i) {
        strategic_opportunity_costs[i].clear();
        // Strategic direction and composition are projected from native owners below.
        const auto& player = player_envs[i].info;
        const auto& economy = player_envs[i].economy;
        const double power = board_power(i);
        const auto current_stage = stage_for_round(round + 1);
        const auto current_round = static_cast<std::int32_t>(round + 1);

        // Native owners receive a dedicated refresh from live engine facts.
        // Native strategic state is refreshed from canonical owners and live engine facts.
        auto native_composition = refresh_native_composition_candidates(i, current_round);
        auto& strategic_native_generation = native_composition.generation;
        auto& strategic_native_owned = native_composition.owned;
        auto& physical_star_counts_by_unit = native_composition.physical_star_counts_by_unit;

        // Refresh native strategic owners before the remaining economic
        // native runtime. This path consumes live native facts and its own state.
        refresh_native_strategic_runtime(
            i, current_round, economy, player_envs[i].info, power,
            strategic_native_generation, strategic_native_owned,
            composition_intelligence_native_candidates[i],
            player_envs[i].shop, pool, trait_milestones);

        // Raw shop snapshot shared by the native composition evaluation pipeline.
        const auto& strategic_shop = player_envs[i].shop;

        // BEGIN ISOLATED NATIVE PLANNER BOUNDARY.
        // This block derives version-bound priorities/lineup and records diagnostics.
        // It never publishes a composition or executes actions; exceptions must not
        const bool native_evaluation_completed =
            composition_intelligence::run_shadow_isolated([&]() {
        {
            // Native strategic planners consume the canonical active composition
            // and publish same-version priorities/lineup for engine consumers.
            // PPO observations, masks, rewards and executed actions remain unchanged.
            strategy::StrategicSharedContext strategic_context;
            strategic_context.match_id = episode_id;
            strategic_context.player_id = static_cast<std::int32_t>(i);
            strategic_context.round = static_cast<std::uint32_t>(current_round);
            strategic_context.sequence = strategic_context_sequences[i] + 1;
            strategic_context.stage = current_stage;
            strategic_context.evidence.stage = true;
            strategic_context.hp = static_cast<double>(player.hp);
            strategic_context.gold = economy.gold;
            strategic_context.level = economy.level;
            strategic_context.xp = economy.xp;
            strategic_context.xp_to_next = std::max(0,
                economy_engine.get_xp_to_next(economy));
            strategic_context.interest_if_resolved_now =
                economy_engine.get_interest(economy.gold);
            strategic_context.win_streak = economy.win_streak;
            strategic_context.loss_streak = economy.loss_streak;
            strategic_context.board_power = power;
            strategic_context.evidence.hp = true;
            strategic_context.evidence.gold = true;
            strategic_context.evidence.level = true;
            strategic_context.evidence.xp = true;
            strategic_context.evidence.xp_to_next = true;
            strategic_context.evidence.interest_if_resolved_now = true;
            strategic_context.evidence.streaks = true;
            strategic_context.evidence.board_power = true;
            strategic_context.current_composition_direction =
                strategic_planner_commitments[i].composition_direction;
            strategic_context.current_composition_focus.clear();
            strategic_context.current_core_traits.clear();
            strategic_context.composition_locked = false;
            strategic_context.current_direction_viable = false;
            strategic_context.current_direction_score = 0.0;
            strategic_context.alive = player.alive;

            const auto active_native_direction = std::find_if(
                strategic_native_generation.candidates.begin(),
                strategic_native_generation.candidates.end(),
                [&](const auto& candidate) {
                    return candidate.direction ==
                        strategic_context.current_composition_direction;
                });
            if (active_native_direction != strategic_native_generation.candidates.end()) {
                strategic_context.current_direction_viable = true;
                strategic_context.current_direction_score =
                    active_native_direction->score;
                strategic_context.current_core_traits =
                    active_native_direction->completed_traits;
                strategic_context.evidence.current_direction = true;
                if (!active_native_direction->completed_traits.empty())
                    strategic_context.current_composition_focus =
                        active_native_direction->completed_traits.front();
            }

            double lobby_power_sum = 0.0;
            std::int32_t lobby_alive_count = 0;
            for (std::size_t other = 0; other < kPlayersPerLobby; ++other) {
                if (!player_envs[other].info.alive) continue;
                lobby_power_sum += board_power(other);
                ++lobby_alive_count;
            }
            strategic_context.lobby_average_board_power =
                lobby_alive_count > 0 ? lobby_power_sum / lobby_alive_count : power;
            strategic_context.relative_board_power =
                strategic_context.lobby_average_board_power > 0.0
                    ? power / strategic_context.lobby_average_board_power : 1.0;
            strategic_context.evidence.relative_board_power =
                lobby_alive_count > 0 && strategic_context.lobby_average_board_power > 0.0;
            // Only the guaranteed base-gold component is projected. Interest,
            // streak and victory gold depend on the later combat/action state and
            // remain separate from this one-round deterministic fact.
            strategic_context.projected_next_round_income =
                EconomyEngine::get_base_round_gold(static_cast<std::int32_t>(current_round + 1));
            strategic_context.evidence.projected_next_round_income = true;
            strategic_context.evidence.estimated_incoming_damage = false;
            strategic_context.evidence.elimination_risk = false;
            strategic_context.evidence.progression_plan = false;

            // A calibrated provider may publish exactly one risk envelope for
            // this next decision sequence. Stale, partial or experimental
            // predictions remain unavailable and never reach economic scoring.
            if (pending_combat_prediction_evidence[i].has_value()) {
                const bool applied = combat_evidence::apply_to_economic_context(
                    *pending_combat_prediction_evidence[i], strategic_context);
                pending_combat_prediction_events.emplace_back(
                    std::string(applied ? "COMBAT_PREDICTION_EVIDENCE_APPLIED"
                                        : "COMBAT_PREDICTION_EVIDENCE_REJECTED") +
                    " player=" + std::to_string(i) +
                    " sequence=" + std::to_string(
                        pending_combat_prediction_evidence[i]->sequence) +
                    " horizon=" + std::to_string(
                        pending_combat_prediction_evidence[i]->horizon_rounds) +
                    " source=" + pending_combat_prediction_evidence[i]->source);
                pending_combat_prediction_evidence[i].reset();
            }

            const auto append_owned_candidate = [&](const UnitInstance& unit,
                                                    bool on_board) {
                const auto* definition = catalog->find_by_id(
                    unit.champion_internal_id);
                if (!definition) return;
                strategy::StrategicUnitCandidate candidate;
                candidate.champion_id = definition->internal_id;
                candidate.champion_key = definition->api_name;
                candidate.cost = definition->cost;
                candidate.star = unit.star;
                const auto copies = strategic_native_owned.find(definition->internal_id);
                candidate.copies_owned = copies == strategic_native_owned.end()
                    ? 0 : copies->second.copies;
                const auto physical_tiers = physical_star_counts_by_unit.find(definition->internal_id);
                if (physical_tiers != physical_star_counts_by_unit.end())
                    candidate.copies_by_star = physical_tiers->second;
                candidate.on_board = on_board;
                candidate.on_bench = !on_board;
                candidate.is_core = active_native_direction !=
                    strategic_native_generation.candidates.end() &&
                    std::find(active_native_direction->unit_ids.begin(),
                              active_native_direction->unit_ids.end(),
                              definition->internal_id) !=
                        active_native_direction->unit_ids.end();
                // Only completed, UUID-attributed board-unit damage share is
                // consumed here; it is a narrow simulator observation, not a
                // calibrated measure of total strategic contribution.
                candidate.board_contribution = copies == strategic_native_owned.end()
                    ? 0.0 : copies->second.board_contribution;
                candidate.board_contribution_available = copies != strategic_native_owned.end() &&
                    copies->second.board_contribution_available;
                candidate.composition_fit =
                    !strategic_context.current_composition_direction.empty() &&
                    std::find(definition->traits.begin(), definition->traits.end(),
                              strategic_context.current_composition_direction) !=
                        definition->traits.end() ? 1.0 : 0.0;
                candidate.item_fit = copies == strategic_native_owned.end()
                    ? 0.0 : copies->second.item_fit;
                candidate.item_fit_available = copies != strategic_native_owned.end() &&
                    copies->second.item_fit_available;
                if (copies != strategic_native_owned.end()) {
                    candidate.item_fit_source = copies->second.item_fit_source;
                    candidate.item_fit_uncertainty = copies->second.item_fit_uncertainty;
                }
                candidate.traits = definition->traits;
                for (const auto& item : unit.items) {
                    if (!item.grants_trait.empty() &&
                        std::find(candidate.traits.begin(), candidate.traits.end(),
                                  item.grants_trait) == candidate.traits.end())
                        candidate.traits.push_back(item.grants_trait);
                }
                strategic_context.owned_units.push_back(std::move(candidate));
            };
            for (const auto& unit : player_envs[i].board)
                if (unit) append_owned_candidate(*unit, true);
            for (const auto& unit : player_envs[i].bench)
                if (unit) append_owned_candidate(*unit, false);

            // Reuse the independently generated lineups above; do not regenerate
            // from or adapt a competing composition source.
            auto& generation = strategic_context.candidate_generation;
            generation.anchors_considered =
                strategic_native_generation.directions_considered;
            generation.candidates_generated = static_cast<std::uint32_t>(
                strategic_native_generation.candidates.size());
            generation.no_candidate_reason = strategic_native_generation.reason;

            for (const auto& composition : strategic_native_generation.candidates) {
                const auto* definition = catalog->find_by_id(
                    composition.anchor_champion_id);
                if (!definition) {
                    ++generation.rejected_missing_champion_definition;
                    continue;
                }

                strategy::StrategicAnchorCandidate anchor;
                anchor.unit.champion_id = definition->internal_id;
                anchor.unit.champion_key = definition->api_name;
                anchor.unit.cost = definition->cost;
                anchor.unit.composition_fit = 1.0;
                anchor.unit.traits = definition->traits;
                anchor.target_composition_direction = composition.direction;
                anchor.composition_identity = composition.identity;
                anchor.candidate_unit_ids = composition.unit_ids;
                anchor.main_carry_id = composition.main_carry_id;
                anchor.candidate_traits = composition.completed_traits;
                anchor.evidence = composition.evidence;
                anchor.anchor_value = composition.score;
                anchor.transition_cost = composition.transition_cost;
                anchor.reusable_owned_units = composition.reusable_owned_units;
                anchor.shop_available = composition.anchor_available_in_shop;

                const auto observed = strategic_native_owned.find(definition->internal_id);
                if (observed != strategic_native_owned.end()) {
                    anchor.unit.star = observed->second.star;
                    anchor.unit.copies_owned = observed->second.copies;
                    anchor.unit.on_board = observed->second.on_board;
                    anchor.unit.on_bench = observed->second.on_bench;
                    anchor.unit.board_contribution =
                        observed->second.board_contribution;
                    anchor.unit.board_contribution_available =
                        observed->second.board_contribution_available;
                    // The generated composition score already consumed
                    // this item-fit evidence. Keep its provenance in anchor.evidence
                    // without adding the same signal a second time in StrategicPlanner.
                    anchor.unit.item_fit = 0.0;
                    anchor.unit.item_fit_available = false;
                } else {
                    anchor.unit.star = 1;
                }

                // Contestation is derived from opponents' observed board/bench
                // copies, not from a legacy strategic plan.
                for (std::size_t opponent = 0;
                     opponent < kPlayersPerLobby; ++opponent) {
                    if (opponent == i || !player_envs[opponent].info.alive)
                        continue;
                    const auto count_contested = [&](const UnitInstance& unit) {
                        if (unit.champion_internal_id == definition->internal_id)
                            anchor.contestation += star_copies(unit.star);
                    };
                    for (const auto& unit : player_envs[opponent].board)
                        if (unit) count_contested(*unit);
                    for (const auto& unit : player_envs[opponent].bench)
                        if (unit) count_contested(*unit);
                }
                strategic_context.anchor_candidates.push_back(std::move(anchor));
            }

            strategy::StrategicEvidenceContextInput evidence_input;
            evidence_input.match_id = episode_id;
            evidence_input.player_id = static_cast<std::int32_t>(i);
            evidence_input.round = static_cast<std::uint32_t>(current_round);
            evidence_input.sequence = ++strategic_context_sequences[i];
            evidence_input.observed_context = strategic_context;
            evidence_input.direction =
                strategic_planner_commitments[i].composition_direction;
            evidence_input.direction_identity =
                evidence_input.direction.empty() ? std::string{} :
                    "direction:v2:" + evidence_input.direction;
            evidence_input.direction_source = "per_player_strategic_commitment";
            evidence_input.focus_traits =
                active_native_direction != strategic_native_generation.candidates.end()
                    ? active_native_direction->completed_traits
                    : std::vector<std::string>{};
            evidence_input.provenance = {
                {"board_bench", "native_player_units", "observed_game_facts"},
                {"shop", "native_shop_snapshot", "observed_game_facts"},
                {"catalog_traits", "native_champion_catalog", "observed_game_facts"},
                {"candidate_lineups", "NativeStrategicCompositionGenerator",
                    "new_architecture_candidate_generation"}
            };
            auto evidence_context =
                strategy::StrategicEvidenceContextBuilder{}.build(
                    std::move(evidence_input));
            if (!evidence_context.valid_for(
                    episode_id, static_cast<std::int32_t>(i),
                    static_cast<std::uint32_t>(current_round))) {
                throw std::runtime_error("strategic_evidence_context_invalid:" +
                    evidence_context.quality_reason);
            }
            static const strategy::StrategicPlanner strategic_planner{};
            auto diagnostic_commitment = strategic_planner_commitments[i];
            const auto strategic_decision = strategic_planner.evaluate(
                evidence_context, diagnostic_commitment);

            // Economic posture and marginal action are independent shadow
            // evaluations. Neither is allowed to alter the policy action path.
            static const strategy::EconomicController economic_controller{};
            const auto economic_decision =
                economic_controller.evaluate(evidence_context.planner_context);

            // Composition Intelligence remains opt-in for engine consumers; native
            // PPO training explicitly enables it in train_native.py.
            if (composition_intelligence_enabled) {
            // Planner priorities/lineup become semantic PPO context. Evaluator
            // recommendations remain diagnostic and never replace PPO action selection.
            try {
            {
                namespace ci = composition_intelligence;
                auto& runtime = composition_intelligence_players[i];
                const auto round_id = static_cast<std::uint32_t>(current_round);
                // Candidate alternatives are generated from this exact native
                // decision context before Composition Intelligence begins its
                // per-cycle reset. Preserve only a set whose identity matches
                // the sequence being published; begin_cycle clears prior-cycle
                // planner outputs and must not erase this fresh PPO sidecar.
                auto current_candidate_set = std::move(runtime.composition_candidate_set);
                if (!current_candidate_set.is_object() ||
                    current_candidate_set.value("schema_version", 0) != 1 ||
                    current_candidate_set.value("match_id", std::uint64_t{0}) != episode_id ||
                    current_candidate_set.value("player_id", -1) != static_cast<std::int32_t>(i) ||
                    current_candidate_set.value("round", std::uint32_t{0}) != round_id ||
                    current_candidate_set.value("source_sequence", std::uint64_t{0}) !=
                        strategic_context_sequences[i]) {
                    current_candidate_set = nullptr;
                }
                runtime.begin_cycle(episode_id, static_cast<std::int32_t>(i), round_id,
                    composition_diagnostics_enabled, composition_diagnostics_debug,
                    std::move(current_candidate_set));
                const auto active_before = runtime.active.current();
                ci::CompositionEvaluationContext composition_context;
                // TransitionManager hysteresis is scoped to the real match/player
                // identity. Do not rely on the per-player runtime instance as an
                // implicit substitute for the identity carried by its contract.
                composition_context.match_id = episode_id;
                composition_context.player_id = static_cast<std::int32_t>(i);
                composition_context.round = round_id;
                composition_context.level = economy.level;
                composition_context.gold = economy.gold;

                std::unordered_map<std::int32_t, ci::OwnedUnitEvidence> owned_evidence;
                std::unordered_map<std::int32_t, ci::UnitPriorityOwnedUnit> owned_priority;
                std::unordered_map<std::int32_t, ci::UnitPriorityEvidence> unit_evidence;
                std::unordered_set<std::int32_t> on_board_ids;
                std::unordered_map<std::string, std::int32_t> board_trait_counts;
                std::unordered_map<std::int32_t, double> board_contribution_sum;
                std::unordered_map<std::int32_t, double> synergy_contribution_sum;
                std::unordered_map<std::int32_t, std::int32_t> contribution_samples;
                for (const auto& board_unit : player_envs[i].board) {
                    if (!board_unit) continue;
                    const auto* definition = catalog->find_by_id(board_unit->champion_internal_id);
                    if (!definition) continue;
                    for (const auto& trait : definition->traits) ++board_trait_counts[trait];
                }
                const auto trait_threshold_crossed = [&](const std::string& trait,
                                                          std::int32_t count,
                                                          bool removing_owned_unit) {
                    const auto milestones = trait_milestones.find(trait);
                    if (milestones == trait_milestones.end()) return false;
                    for (const auto milestone : milestones->second) {
                        if (removing_owned_unit) {
                            if (count >= milestone && count - 1 < milestone) return true;
                        } else if (count < milestone && count + 1 >= milestone) {
                            return true;
                        }
                    }
                    return false;
                };
                const auto collect_unit = [&](const UnitInstance& unit, bool on_board) {
                    const auto id = unit.champion_internal_id;
                    if (id < 0) return;
                    if (on_board) on_board_ids.insert(id);
                    auto [observed_it, observed_inserted] = owned_evidence.try_emplace(id);
                    auto& observed = observed_it->second;
                    if (observed_inserted) {
                        observed.board_contribution = 0.0;
                        observed.synergy_contribution = 0.0;
                        observed.board_contribution_available = false;
                        observed.synergy_contribution_available = false;
                    }
                    // Attribute each occupied physical board slot independently.
                    // The normalized values are deterministic same-snapshot
                    // counterfactual signals, not calibrated future-value estimates.
                    if (on_board && !unit.uuid.empty()) {
                        const auto full_board = board_evaluation(i);
                        const auto without_unit = board_evaluation_without_unit(i, unit.uuid);
                        if (full_board.unit_count > without_unit.unit_count) {
                            const double board_delta = full_board.total_score - without_unit.total_score;
                            const double synergy_delta =
                                full_board.trait_coherence_score - without_unit.trait_coherence_score;
                            board_contribution_sum[id] += std::clamp(0.5 + board_delta, 0.0, 1.0);
                            synergy_contribution_sum[id] += std::clamp(0.5 + 3.0 * synergy_delta, 0.0, 1.0);
                            ++contribution_samples[id];
                        }
                    }
                    observed.champion_id = id;
                    const auto physical_tiers = physical_star_counts_by_unit.find(id);
                    observed.copies = physical_tiers != physical_star_counts_by_unit.end()
                        ? strategy::owned_star_equivalent_copies(physical_tiers->second) : 0;
                    observed.highest_star = std::max(observed.highest_star, unit.star);
                    if (physical_tiers != physical_star_counts_by_unit.end())
                        observed.copies_by_star = physical_tiers->second;
                    for (const auto& item : unit.items)
                        if (!item.api_name.empty() &&
                            std::find(observed.equipped_item_ids.begin(), observed.equipped_item_ids.end(), item.api_name) == observed.equipped_item_ids.end())
                            observed.equipped_item_ids.push_back(item.api_name);
                    auto& priority = owned_priority[id];
                    priority.champion_id = id;
                    priority.copies = observed.copies;
                    priority.highest_star = std::max(priority.highest_star, unit.star);
                    if (physical_tiers != physical_star_counts_by_unit.end())
                        priority.copies_by_star = physical_tiers->second;
                    priority.on_board = priority.on_board || on_board;
                    priority.equipped_item_ids = observed.equipped_item_ids;
                    const auto* definition = catalog->find_by_id(id);
                    if (definition) {
                        auto [evidence_it, evidence_inserted] = unit_evidence.try_emplace(id);
                        auto& evidence = evidence_it->second;
                        if (evidence_inserted) {
                            evidence.board_contribution = 0.0;
                            evidence.synergy_contribution = 0.0;
                        }
                        evidence.champion_id = id;
                        // Use the averaged physical-slot counterfactual evidence
                        // collected above. Bench-only units remain explicitly unavailable.
                        evidence.board_contribution = observed.board_contribution;
                        evidence.board_contribution_available =
                            observed.board_contribution_available;
                        evidence.synergy_contribution = observed.synergy_contribution;
                        evidence.synergy_contribution_available =
                            observed.synergy_contribution_available;
                        for (const auto& trait : definition->traits) {
                            const auto count = board_trait_counts[trait];
                            observed.completes_active_trait = observed.completes_active_trait ||
                                trait_threshold_crossed(trait, count, on_board);
                        }
                        evidence.trait_completion = evidence.trait_completion ||
                            observed.completes_active_trait;
                        // Confidence describes deterministic source completeness, not
                        // a calibrated probability of winning or future unit value.
                        evidence.confidence =
                            evidence.board_contribution_available &&
                            evidence.synergy_contribution_available ? 0.65 : 0.0;
                        evidence.copies_toward_next_star =
                            ci::copy_progress_toward_next_star(
                                priority.copies_by_star, priority.highest_star);
                    }
                };
                for (const auto& unit : player_envs[i].board) if (unit) collect_unit(*unit, true);
                for (const auto& unit : player_envs[i].bench) if (unit) collect_unit(*unit, false);
                for (auto& [id, observed] : owned_evidence) {
                    const auto samples = contribution_samples.find(id);
                    if (samples != contribution_samples.end() && samples->second > 0) {
                        const double count = static_cast<double>(samples->second);
                        observed.board_contribution = std::clamp(
                            board_contribution_sum[id] / count, 0.0, 1.0);
                        observed.synergy_contribution = std::clamp(
                            synergy_contribution_sum[id] / count, 0.0, 1.0);
                        observed.board_contribution_available = true;
                        observed.synergy_contribution_available = true;
                    }
                    // UnitPriorityEvidence is created while physical units are
                    // collected; publish the completed per-champion aggregate only
                    // after every physical board slot has contributed.
                    const auto aggregated_evidence = unit_evidence.find(id);
                    if (aggregated_evidence != unit_evidence.end()) {
                        aggregated_evidence->second.board_contribution =
                            observed.board_contribution;
                        aggregated_evidence->second.board_contribution_available =
                            observed.board_contribution_available;
                        aggregated_evidence->second.synergy_contribution =
                            observed.synergy_contribution;
                        aggregated_evidence->second.synergy_contribution_available =
                            observed.synergy_contribution_available;
                        aggregated_evidence->second.confidence =
                            observed.board_contribution_available &&
                            observed.synergy_contribution_available ? 0.65 : 0.0;
                    }
                    const auto priority = owned_priority.find(id);
                    const bool single_unupgraded_bench_unit = priority != owned_priority.end() &&
                        !priority->second.on_board && priority->second.copies_by_star[1] == 1 &&
                        priority->second.copies_by_star[2] == 0 &&
                        priority->second.copies_by_star[3] == 0;
                    observed.explicit_sell_candidate = single_unupgraded_bench_unit &&
                        observed.equipped_item_ids.empty() &&
                        observed.board_contribution_available &&
                        observed.synergy_contribution_available &&
                        observed.board_contribution < 0.25 &&
                        observed.synergy_contribution < 0.25 &&
                        !observed.completes_active_trait;
                    observed.explicit_sell_candidate = observed.explicit_sell_candidate &&
                        observed.copies == 1 && observed.highest_star == 1;
                    composition_context.owned_units.push_back(observed);
                }
                // Missing target units also receive explicit evidence so trait
                // completion and affordable shop progress are not lost at lookup.
                if (active_before) {
                    for (const auto& target : active_before->candidate.units) {
                        const auto* definition = catalog->find_by_id(target.champion_id);
                        if (!definition) continue;
                        auto [evidence_it, evidence_inserted] =
                            unit_evidence.try_emplace(target.champion_id);
                        auto& evidence = evidence_it->second;
                        if (evidence_inserted) {
                            evidence.board_contribution = 0.0;
                            evidence.synergy_contribution = 0.0;
                        }
                        evidence.champion_id = target.champion_id;
                        evidence.board_contribution_available = false;
                        evidence.synergy_contribution_available = false;
                        // A unit already on board is evaluated as a removal risk
                        // above. Only bench/missing targets are evaluated as an
                        // additional board contribution here.
                        if (!on_board_ids.count(target.champion_id)) {
                            for (const auto& trait : definition->traits) {
                                const auto count = board_trait_counts[trait];
                                evidence.trait_completion = evidence.trait_completion ||
                                    trait_threshold_crossed(trait, count, false);
                            }
                        }
                        evidence.confidence = std::max(evidence.confidence, 0.75);
                    }
                }

                // Adapt each source independently, then combine only validated candidates.
                auto source_candidates = composition_intelligence_candidates;
                const auto& native_candidates =
                    composition_intelligence_native_candidates[i];
                source_candidates.insert(source_candidates.end(),
                    native_candidates.begin(), native_candidates.end());

                for (const auto& candidate : source_candidates) {
                    ci::CandidateEvidence evidence;
                    evidence.composition_id = candidate.composition_id;
                    evidence.source = ci::CompositionEvidenceSource::ObservedBoard;
                    std::size_t board_hits = 0, owned_hits = 0, available_hits = 0;
                    double estimated_cost = 0.0;
                    for (const auto& target : candidate.units) {
                        if (on_board_ids.count(target.champion_id)) ++board_hits;
                        if (const auto found = owned_evidence.find(target.champion_id); found != owned_evidence.end()) {
                            ++owned_hits;
                        }
                        const auto* definition = catalog->find_by_id(target.champion_id);
                        if (definition) {
                            if (pool && pool->available(target.champion_id) > 0) ++available_hits;
                            if (!owned_evidence.count(target.champion_id)) estimated_cost += definition->cost;
                        }
                    }
                    const double size = static_cast<double>(std::max<std::size_t>(1, candidate.units.size()));
                    evidence.board_fit = static_cast<double>(board_hits) / size;
                    evidence.board_fit_available = true;
                    evidence.availability = static_cast<double>(available_hits) / size;
                    // Item-bearing-unit ratio is not item fit. Real item/profile
                    // compatibility is computed by ItemFitCache in item evidence.
                    evidence.item_fit = 0.0;
                    evidence.economy_feasibility = estimated_cost <= 0.0 ? 1.0 :
                        std::clamp(static_cast<double>(std::max(0, economy.gold)) / std::max(1.0, estimated_cost), 0.0, 1.0);
                    evidence.estimated_gold_cost = estimated_cost;
                    evidence.evidence_confidence = owned_hits > 0 ? 0.75 : 0.55;
                    composition_context.candidate_evidence.push_back(std::move(evidence));
                }

                if (composition_diagnostics_debug) runtime.mark_stage("candidate_sources", source_candidates.empty() ? "unavailable" : "completed",
                    source_candidates.empty() ? "no validated Native or OP.GG candidates" : "validated candidates received",
                    active_before);
                const auto proposal = runtime.transitions.propose(active_before, source_candidates, composition_context);
                if (composition_diagnostics_debug) runtime.mark_stage("candidate_evaluation",
                    proposal.target ? "completed" : "partial",
                    proposal.reason, active_before);
                // Composition publication belongs exclusively to the native
                // UnifiedStrategicRuntime. This pipeline may propose and
                // record alternatives, but must not compete for the canonical owner.
                const std::optional<ci::CompositionTransition> published_transition;
                const auto active = runtime.active.current();
                if (composition_diagnostics_debug) runtime.mark_stage("transition_publication",
                    proposal.approved ? "diagnostic_only" : "skipped",
                    proposal.approved
                        ? "native_strategic_runtime_owns_composition_publication"
                        : "proposal not approved",
                    active);
                ci::PlannerEvidenceSnapshot evidence;
                const auto version = active ? active->version : 0;
                evidence.match_id = episode_id;
                evidence.player_id = static_cast<std::int32_t>(i);
                evidence.composition_id = active ? active->candidate.composition_id : "";
                evidence.composition_version = version;
                evidence.round = round_id;
                evidence.sequence = strategic_context_sequences[i];
                if (version > 0) {
                    evidence.economy = ci::PlannerEvidenceAdapters::economic(
                        strategic_context, economic_decision, round_id,
                        static_cast<std::int32_t>(i));
                    evidence.board = ci::PlannerEvidenceAdapters::board(
                        board_evaluation(i), round_id, round_id,
                        strategic_context_sequences[i]);
                    if (player_envs[i].item_engine) {
                        items::ItemPlayerState item_state;
                        item_state.components = player_envs[i].item_engine->components();
                        item_state.inventory = player_envs[i].item_engine->inventory();
                        std::vector<ci::ItemUnitBinding> item_bindings;
                        std::unordered_map<std::string, items::UnitProfile> semantic_profiles_by_uuid;
                        for (auto& profile : semantic_item_unit_profiles(i))
                            semantic_profiles_by_uuid.emplace(profile.uuid, std::move(profile));
                        const auto append_item_binding = [&](const UnitInstance& unit) {
                            const auto* definition = catalog->find_by_id(unit.champion_internal_id);
                            if (!definition || unit.uuid.empty()) return;
                            const auto profile = semantic_profiles_by_uuid.find(unit.uuid);
                            if (profile == semantic_profiles_by_uuid.end()) return;
                            item_state.equipped_by_unit_uuid[unit.uuid] =
                                player_envs[i].item_engine->equipped(unit.uuid);
                            item_bindings.push_back({
                                definition->internal_id,
                                profile->second,
                                "derived:UnitCombatClassifier(ChampionDefinition+observed_stats+ability+items)",
                                active ? "derived:ActiveCompositionManager.core_unit_catalog_traits"
                                       : "unavailable_without_active_composition",
                                active ? active->candidate.composition_id : std::string{},
                                active ? active->version : 0
                            });
                        };
                        for (const auto& unit : player_envs[i].board) if (unit) append_item_binding(*unit);
                        for (const auto& unit : player_envs[i].bench) if (unit) append_item_binding(*unit);
                        auto& fit_cache = strategic_item_fit_caches[i];
                        if (!fit_cache ||
                            !fit_cache->uses(player_envs[i].item_engine.get())) {
                            fit_cache = std::make_unique<items::ItemFitCache>(
                                player_envs[i].item_engine.get());
                        }
                        evidence.items = ci::PlannerEvidenceAdapters::item(
                            *player_envs[i].item_engine, item_state, item_bindings,
                            round_id, round_id, fit_cache.get(),
                            strategic_context_sequences[i]);
                    }
                }
                if (composition_diagnostics_debug) runtime.mark_stage("planner_evidence", version > 0 ? "completed" : "skipped",
                    version > 0 ? "economy/board/item evidence bound to active version" : "no active composition version",
                    active);

                // Bind shop offers and affordability to the same active-composition
                // evidence snapshot. Unknown cost/gold must never make an offer affordable.
                for (auto& [champion_id, priority_evidence] : unit_evidence) {
                    if (const auto* definition = catalog->find_by_id(champion_id))
                        priority_evidence.unit_cost = definition->cost;
                    if (strategic_shop) {
                        for (const auto& offer : strategic_shop->offers()) {
                            if (offer && offer->champion_internal_id == champion_id)
                                ++priority_evidence.copies_in_shop;
                        }
                    }
                    // Pool availability is a separate source from owned and shop
                    // copies. Unknown pool state stays unknown, never zero.
                    if (pool)
                        priority_evidence.pool_remaining = pool->available(champion_id);
                }

                ci::UnitPriorityContext priority_context;
                priority_context.planner_evidence = &evidence;
                priority_context.match_id = episode_id;
                priority_context.player_id = static_cast<std::int32_t>(i);
                priority_context.round = round_id;
                priority_context.sequence = strategic_context_sequences[i];
                priority_context.gold_available = economy.gold;
                if (active) {
                    priority_context.composition_id = active->candidate.composition_id;
                    priority_context.composition_version = active->version;
                    if (proposal.target) priority_context.transition = proposal.transition;
                }
                for (const auto& pair : owned_priority) priority_context.owned_units.push_back(pair.second);
                for (const auto& pair : unit_evidence) priority_context.evidence.push_back(pair.second);
                const auto priorities = ci::UnitPriorityPlanner{}.resolve(active, priority_context);
                if (composition_diagnostics_debug) runtime.mark_stage("unit_priorities", priorities.stale ? "unavailable" : "completed",
                    priorities.stale ? priorities.stale_reason : "priorities resolved against active version",
                    active);

                ci::LineupPlannerContext lineup_context;
                lineup_context.level = static_cast<std::uint32_t>(std::max(1, economy.level));
                lineup_context.board_capacity = static_cast<std::uint32_t>(std::clamp(economy.level, 1, 10));
                lineup_context.current_board_ids.assign(on_board_ids.begin(), on_board_ids.end());
                lineup_context.planner_evidence = &evidence;
                lineup_context.match_id = episode_id;
                lineup_context.player_id = static_cast<std::int32_t>(i);
                lineup_context.round = round_id;
                lineup_context.sequence = strategic_context_sequences[i];
                const auto lineup = ci::LineupPlanner{}.plan(active, priorities, lineup_context);
                // Keep the planner products attached to this player's runtime so
                // engine consumers read the exact same composition version and
                // evidence snapshot instead of reconstructing duplicated planned-unit arrays.
                runtime.planner_evidence = evidence;
                runtime.unit_priorities = priorities;
                runtime.lineup = lineup;
                // Candidate alternatives are published by the native strategic
                // evidence builder, which owns the exact candidate set and sequence.
                runtime.planner_outputs_valid = active.has_value() &&
                    !priorities.stale && !lineup.stale &&
                    priorities.composition_id == active->candidate.composition_id &&
                    priorities.composition_version == active->version &&
                    lineup.composition_id == active->candidate.composition_id &&
                    lineup.composition_version == active->version;

                // The target level is a separate, versioned composition-plan
                // decision. It consumes only native game facts and never changes
                // the active composition or issues an XP action.
                ci::CompositionTargetLevelEvidence target_level_evidence;
                target_level_evidence.round = round_id;
                target_level_evidence.stage = current_stage;
                target_level_evidence.current_level = economy.level;
                target_level_evidence.gold = economy.gold;
                target_level_evidence.hp = static_cast<double>(player.hp);
                target_level_evidence.board_strength = board_evaluation(i).total_score;
                if (active) {
                    const auto& candidate = active->candidate;
                    target_level_evidence.target_unit_count =
                        static_cast<std::uint32_t>(candidate.units.size());
                    const auto is_offered_in_current_shop = [&](std::int32_t champion_id) {
                        if (!strategic_shop) return false;
                        for (const auto& offer : strategic_shop->offers()) {
                            if (offer && offer->champion_internal_id == champion_id) return true;
                        }
                        return false;
                    };
                    std::uint32_t available_target_units = 0;
                    std::int32_t target_unit_cost_total = 0;
                    bool availability_complete = true;
                    bool target_unit_costs_complete = true;
                    for (const auto& target_unit : candidate.units) {
                        const bool owned = owned_evidence.count(target_unit.champion_id) > 0;
                        const bool offered = is_offered_in_current_shop(target_unit.champion_id);
                        if (owned || offered ||
                            (pool && pool->available(target_unit.champion_id) > 0))
                            ++available_target_units;
                        else if (!pool)
                            availability_complete = false;

                        const auto* target_definition =
                            catalog->find_by_id(target_unit.champion_id);
                        if (!target_definition || target_definition->cost < 1 ||
                            target_definition->cost > 5) {
                            target_unit_costs_complete = false;
                        } else {
                            target_unit_cost_total += target_definition->cost;
                        }
                    }
                    if (availability_complete)
                        target_level_evidence.available_target_units = available_target_units;
                    if (target_unit_costs_complete && target_unit_cost_total > 0)
                        target_level_evidence.target_unit_cost_total = target_unit_cost_total;

                    const auto* carry_definition =
                        catalog->find_by_id(candidate.main_carry_id);
                    if (carry_definition) {
                        target_level_evidence.main_carry_cost = carry_definition->cost;
                        const bool carry_owned =
                            owned_evidence.count(candidate.main_carry_id) > 0;
                        if (carry_owned || is_offered_in_current_shop(candidate.main_carry_id))
                            target_level_evidence.main_carry_available = true;
                        else if (pool)
                            target_level_evidence.main_carry_available =
                                pool->available(candidate.main_carry_id) > 0;
                    }
                }
                const auto target_level_update = ci::CompositionTargetLevelPlanner::update(
                    runtime.target_level_plan, active, target_level_evidence);
                runtime.target_level_plan = target_level_update.plan;
                if (composition_diagnostics_debug) {
                    runtime.mark_stage(
                        "composition_target_level",
                        runtime.target_level_plan.valid &&
                            runtime.target_level_plan.evidence_current ? "completed" : "unavailable",
                        runtime.target_level_plan.reason,
                        active);
                }

                if (composition_diagnostics_debug) runtime.mark_stage("lineup", lineup.stale ? "unavailable" : "completed",
                    lineup.stale ? lineup.stale_reason : lineup.status, active);

                // Build the native action snapshot before evaluating candidates.
                // Every candidate is tied to this exact sequence and physical slot.
                ci::StrategicActionNativeSnapshot native_action_state;
                native_action_state.match_id = episode_id;
                native_action_state.player_id = static_cast<std::int32_t>(i);
                native_action_state.round = round_id;
                native_action_state.sequence = strategic_context_sequences[i];
                native_action_state.composition_id = active
                    ? active->candidate.composition_id : std::string{};
                native_action_state.composition_version = active ? active->version : 0;
                native_action_state.gold = strategic_context.gold;
                native_action_state.alive = strategic_context.alive;
                populate_strategic_action_masks(i, native_action_state);
                native_action_state.shop_champion_ids.fill(-1);
                native_action_state.bench_champion_ids.fill(-1);
                native_action_state.board_champion_ids.fill(-1);
                native_action_state.bench_unit_uuids.fill(std::string{});
                native_action_state.board_unit_uuids.fill(std::string{});
                for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                    const auto* unit = player_envs[i].shop
                        ? player_envs[i].shop->get_unit(static_cast<std::int32_t>(slot)) : nullptr;
                    if (unit) native_action_state.shop_champion_ids[slot] = unit->champion_internal_id;
                }
                for (std::size_t slot = 0; slot < kBenchSlots; ++slot)
                    if (player_envs[i].bench[slot]) {
                        native_action_state.bench_champion_ids[slot] =
                            player_envs[i].bench[slot]->champion_internal_id;
                        native_action_state.bench_unit_uuids[slot] =
                            player_envs[i].bench[slot]->uuid;
                    }
                for (std::size_t slot = 0; slot < kBoardSlots; ++slot)
                    if (player_envs[i].board[slot]) {
                        native_action_state.board_champion_ids[slot] =
                            player_envs[i].board[slot]->champion_internal_id;
                        native_action_state.board_unit_uuids[slot] =
                            player_envs[i].board[slot]->uuid;
                    }

                std::unordered_map<std::int32_t, std::int32_t> unit_costs;
                for (const auto id : native_action_state.shop_champion_ids)
                    if (id >= 0) {
                        const auto* definition = catalog->find_by_id(id);
                        if (definition) unit_costs[id] = definition->cost;
                    }
                for (const auto& priority : priorities.units)
                    if (priority.champion_id >= 0) {
                        const auto* definition = catalog->find_by_id(priority.champion_id);
                        if (definition) unit_costs[priority.champion_id] = definition->cost;
                    }
                const auto candidate_build = ci::StrategicActionCandidateBuilder{}.build(
                    strategic_context, active, priorities, lineup, native_action_state, unit_costs,
                    composition_diagnostics_enabled);
                strategic_context.action_candidates = candidate_build.candidates;
                evidence_context.planner_context.action_candidates = candidate_build.candidates;
                if (composition_diagnostics_debug) runtime.mark_stage("action_candidate_generation",
                    candidate_build.status == "candidates_generated" ? "completed" : "unavailable",
                    candidate_build.status, active);

                // The frozen baseline evaluator exists only for diagnostics/comparison.
                // It is not a PPO input and is skipped in the normal training mode.
                ci::CompositionActionEvaluation composition_actions;
                if (composition_diagnostics_enabled) {
                    if (active) {
                        composition_actions = ci::CompositionActionEvaluator{}.evaluate(
                            active, priorities, lineup, strategic_context, economic_decision,
                            strategy::StrategicActionKind::None, &evidence, episode_id);
                    } else {
                        composition_actions.stale = true;
                        composition_actions.stale_reason = "no active composition";
                        composition_actions.evaluation.shadow_only = true;
                    }
                    if (composition_diagnostics_debug) runtime.mark_stage("action_evaluation",
                        composition_actions.stale ? "unavailable" : "completed",
                        composition_actions.stale ? composition_actions.stale_reason :
                            "frozen #209 baseline action evaluation completed in Shadow mode", active);
                }

                // Independent contextual evaluator: same original context/candidate
                // list, but separate contracts and scoring. Its failure is isolated
                // and cannot prevent baseline diagnostics from being recorded.
                ci::ContextualActionEvaluation contextual_actions;
                try {
                    contextual_actions = ci::ContextualActionEvaluator{}.evaluate(
                        active, priorities, lineup, strategic_context, &evidence, episode_id);
                } catch (const std::exception& contextual_error) {
                    contextual_actions.stale = true;
                    contextual_actions.stale_reason =
                        std::string("contextual_evaluator_exception: ") + contextual_error.what();
                    contextual_actions.rationale = "contextual_evaluator_failed_isolated";
                } catch (...) {
                    contextual_actions.stale = true;
                    contextual_actions.stale_reason = "contextual_evaluator_exception: unknown";
                    contextual_actions.rationale = "contextual_evaluator_failed_isolated";
                }
                if (composition_diagnostics_debug) runtime.mark_stage("contextual_action_evaluation",
                    contextual_actions.stale ? "unavailable" : "completed",
                    contextual_actions.stale ? contextual_actions.stale_reason :
                        "independent contextual evaluator completed in Shadow mode", active);
                // The ContextualActionEvaluator remains diagnostic-only.
                // Its opportunity estimates are intentionally not projected as
                // native reward evidence; the PPO component is built at the
                // action boundary from legal shop offers and physical copy state.
                strategic_opportunity_costs[i].clear();

                if (composition_diagnostics_enabled) {
                // Resolve the independent recommendation against the exact current
                // native slots and masks. The result is audit-only: it is never fed
                // into step(), PPO, the action queue, or game-state mutation.
                ci::StrategicPositionProposal positioning_proposal;
                const auto selected_position = std::find_if(
                    candidate_build.positioning.begin(), candidate_build.positioning.end(),
                    [&](const auto& proposal) {
                        return proposal.champion_id == contextual_actions.recommended_champion_id;
                    });
                if (contextual_actions.recommended_action == strategy::StrategicActionKind::DeployOrMove &&
                    !contextual_actions.stale && selected_position != candidate_build.positioning.end()) {
                    positioning_proposal = *selected_position;
                } else {
                    positioning_proposal.reason =
                        contextual_actions.recommended_action == strategy::StrategicActionKind::DeployOrMove
                            ? "no_positioning_proposal_for_selected_candidate"
                            : "no_selected_deploy_or_move_recommendation";
                }

                const auto recommendation_id = std::to_string(episode_id) + ":" +
                    std::to_string(i) + ":" + std::to_string(strategic_context_sequences[i]) + ":" +
                    (active ? active->candidate.composition_id : std::string("no-composition"));
                ci::StrategicActionResolutionRequest resolution_request;
                resolution_request.recommendation_id = recommendation_id;
                resolution_request.expected_snapshot_sequence = strategic_context_sequences[i];
                resolution_request.recommendation = &contextual_actions;
                resolution_request.source_context = &strategic_context;
                resolution_request.current_state = &native_action_state;
                const auto action_resolution =
                    strategic_action_executors[i].resolve(resolution_request);
                if (composition_diagnostics_debug) runtime.mark_stage("native_action_resolution",
                    action_resolution.accepted ? "completed" : "unavailable",
                    action_resolution.accepted ? action_resolution.resolution_reason :
                        action_resolution.resolution_reason + ":" + action_resolution.validation_reason,
                    active);

                // Correlate the prior round's recommendation with the next
                // observed native state. This is diagnostic-only: it never feeds
                // PPO, reward, action selection, or game execution.
                std::optional<ci::CompositionOutcomeObservation> later_outcome;
                auto& outcome_baseline = composition_outcome_baselines[i];
                const double observed_hp = player_envs[i].info.hp;
                const double observed_board_score = board_evaluation(i).total_score;
                const bool same_episode_baseline =
                    outcome_baseline.valid && outcome_baseline.episode_id == episode_id;
                if (same_episode_baseline && round_id > outcome_baseline.round) {
                    ci::CompositionOutcomeObservation observation;
                    observation.observed_round = round_id;
                    observation.placement = player_envs[i].info.placement;
                    observation.health_delta = observed_hp - outcome_baseline.hp;
                    observation.board_score_delta =
                        observed_board_score - outcome_baseline.board_score;
                    observation.note =
                        "next-round native observation; board score delta may include intervening board changes; correlation only";
                    later_outcome = std::move(observation);
                }
                if (!same_episode_baseline || round_id > outcome_baseline.round) {
                    outcome_baseline.episode_id = episode_id;
                    outcome_baseline.round = round_id;
                    outcome_baseline.hp = observed_hp;
                    outcome_baseline.board_score = observed_board_score;
                    outcome_baseline.valid = true;
                }

                const auto diagnostic = runtime.recorder.capture(
                    round_id, active, proposal, priorities, lineup, evidence,
                    composition_actions, published_transition, later_outcome);
                if (composition_diagnostics_debug) runtime.mark_stage("diagnostic_recording", "completed",
                    "read-only diagnostic snapshot assembled", active);
                auto diagnostic_json = diagnostic.to_json();
                nlohmann::json baseline_candidate_scores = nlohmann::json::array();
                for (std::size_t score_index = 0;
                     score_index < composition_actions.evaluation.candidate_scores.size(); ++score_index) {
                    const auto& score = composition_actions.evaluation.candidate_scores[score_index];
                    baseline_candidate_scores.push_back({
                        {"candidate_index", score_index},
                        {"candidate_id", score_index < composition_actions.candidates.size()
                            ? composition_actions.candidates[score_index].candidate_id : std::string{}},
                        {"kind", static_cast<int>(score.kind)},
                        {"champion_id", score.champion_id},
                        {"available", score.available},
                        {"selected", score.selected},
                        {"components", {
                            {"board", score.board_component},
                            {"survival", score.survival_component},
                            {"streak", score.streak_component},
                            {"composition", score.composition_component},
                            {"upgrade", score.upgrade_component},
                            {"posture", score.posture_component},
                            {"direct_cost", score.direct_cost_component},
                            {"lost_interest", score.lost_interest_component},
                            {"opportunity_cost", score.opportunity_cost_component},
                            {"total", score.total_score}
                        }}
                    });
                }
                bool same_initial_candidate_set =
                    composition_actions.candidates.size() == contextual_actions.candidates.size() &&
                    composition_actions.candidates.size() == strategic_context.action_candidates.size();
                if (same_initial_candidate_set) {
                    for (std::size_t candidate_index = 0;
                         candidate_index < strategic_context.action_candidates.size(); ++candidate_index) {
                        const auto& source = strategic_context.action_candidates[candidate_index];
                        const auto& baseline_candidate = composition_actions.candidates[candidate_index];
                        const auto& contextual_candidate = contextual_actions.candidates[candidate_index];
                        if (baseline_candidate.candidate_index != candidate_index ||
                            contextual_candidate.candidate_index != candidate_index ||
                            baseline_candidate.kind != source.kind ||
                            baseline_candidate.champion_id != source.champion_id ||
                            baseline_candidate.candidate_id != source.candidate_id ||
                            contextual_candidate.kind != source.kind ||
                            contextual_candidate.champion_id != source.champion_id ||
                            contextual_candidate.candidate_id != source.candidate_id) {
                            same_initial_candidate_set = false;
                            break;
                        }
                    }
                }
                const bool comparison_available =
                    !composition_actions.stale && !contextual_actions.stale &&
                    same_initial_candidate_set &&
                    candidate_build.status == "candidates_generated" &&
                    !strategic_context.action_candidates.empty();
                const bool evaluator_diverged = comparison_available &&
                    (composition_actions.evaluation.recommended_action != contextual_actions.recommended_action ||
                     composition_actions.evaluation.recommended_champion_id != contextual_actions.recommended_champion_id);
                nlohmann::json candidate_generation = {
                    {"status", candidate_build.status},
                    {"rejected_missing_cost", candidate_build.rejected_missing_cost},
                    {"rejected_ambiguous_instance", candidate_build.rejected_ambiguous_instance},
                    {"rejected_missing_instance_identity", candidate_build.rejected_missing_instance_identity},
                    {"buy_xp_coverage_reason", candidate_build.buy_xp_coverage_reason},
                    {"hold_coverage_reason", candidate_build.hold_coverage_reason},
                    {"candidate_count", candidate_build.candidates.size()},
                    {"candidates", nlohmann::json::array()}
                };
                for (const auto& candidate : candidate_build.candidates) {
                    candidate_generation["candidates"].push_back({
                        {"candidate_id", candidate.candidate_id},
                        {"source_unit_uuid", candidate.source_unit_uuid},
                        {"source_sequence", candidate.source_sequence},
                        {"kind", static_cast<int>(candidate.kind)},
                        {"champion_id", candidate.champion_id},
                        {"shop_slot", candidate.shop_slot},
                        {"source_slot", candidate.source_slot},
                        {"target_board_slot", candidate.target_board_slot},
                        {"source_is_bench", candidate.source_is_bench},
                        {"gold_cost", candidate.gold_cost},
                        {"direct_gold_cost", candidate.direct_gold_cost},
                        {"lost_interest_cost", candidate.lost_interest_cost},
                        {"lost_interest_evidence_available", candidate.lost_interest_evidence_available},
                        {"opportunity_cost", candidate.opportunity_cost},
                        {"expected_board_delta", candidate.expected_board_delta},
                        {"evidence_source", candidate.evidence_source},
                        {"evidence_horizon_rounds", candidate.evidence_horizon_rounds},
                        {"evidence_uncertainty", candidate.evidence_uncertainty},
                        {"evidence_reason", candidate.evidence_reason},
                        {"available", candidate.available}
                    });
                }
                diagnostic_json["action_evaluator_comparison"] = {
                    {"schema_version", 2},
                    {"candidate_generation", candidate_generation},
                    {"baseline", {
                        {"implementation", "CompositionActionEvaluator#209"},
                        {"recommended_action", static_cast<int>(composition_actions.evaluation.recommended_action)},
                        {"recommended_champion_id", composition_actions.evaluation.recommended_champion_id},
                        {"reason_code", static_cast<int>(composition_actions.evaluation.reason)},
                        {"confidence_not_probability", composition_actions.evaluation.confidence},
                        {"candidate_count", composition_actions.candidates.size()},
                        {"candidate_scores", baseline_candidate_scores},
                        {"stale", composition_actions.stale},
                        {"stale_reason", composition_actions.stale_reason}
                    }},
                    {"contextual", contextual_actions.to_json()},
                    {"strategic_positioning", positioning_proposal.to_json()},
                    {"native_action_resolution", action_resolution.to_json()},
                    {"comparison", {
                        {"comparison_available", comparison_available},
                        {"comparison_reason", comparison_available
                            ? "same_snapshot_legal_candidate_set"
                            : candidate_build.status == "baseline_only_no_legal_actions"
                                ? "no_legal_action_candidates"
                                : "evaluator_or_candidate_set_unavailable"},
                        {"same_initial_candidate_set", same_initial_candidate_set},
                        {"initial_candidate_count", strategic_context.action_candidates.size()},
                        {"baseline_candidate_count", composition_actions.candidates.size()},
                        {"contextual_candidate_count", contextual_actions.candidates.size()},
                        {"diverged", evaluator_diverged},
                        {"divergence_is_diagnostic_not_error", true},
                        {"policy_action_is_not_ground_truth", true}
                    }},
                    {"shadow_only", true},
                    {"executor_connected", true},
                    {"execution_enabled", false},
                    {"native_action_applied", false}
                };

                // Correlate strategic/economic context with the active CI version
                // without feeding recommendations back into either planner.
                ci::ContextBridgeInput bridge_input;
                bridge_input.strategic = &strategic_context;
                bridge_input.strategic_decision = &strategic_decision;
                bridge_input.economic_decision = &economic_decision;
                bridge_input.active_composition = &active;
                bridge_input.expected_player_id = static_cast<std::int32_t>(i);
                bridge_input.expected_round = round_id;
                const auto diagnostic_timestamp_unix_ms = static_cast<std::uint64_t>(
                    std::chrono::duration_cast<std::chrono::milliseconds>(
                        std::chrono::system_clock::now().time_since_epoch()).count());
                const auto context_bridge =
                    ci::StrategicContextBridge::adapt(bridge_input);

                diagnostic_json["context_bridge"] = context_bridge.to_json();
                const auto& planner_input = evidence_context.planner_context;
                const auto optional_evidence_value = [](bool available, auto value) {
                    return available ? nlohmann::json(value) : nlohmann::json(nullptr);
                };
                const auto economic_status = economic_decision.sufficient_evidence
                    ? "available"
                    : (!economic_decision.evidence_invalid.empty() ? "invalid" : "insufficient_evidence");
                const auto economic_posture_name = [](strategy::EconomicPosture posture) {
                    switch (posture) {
                        case strategy::EconomicPosture::AccumulateResources: return "ACCUMULATE_RESOURCES";
                        case strategy::EconomicPosture::PreserveWinStreak: return "PRESERVE_WIN_STREAK";
                        case strategy::EconomicPosture::PreserveLossStreak: return "PRESERVE_LOSS_STREAK";
                        case strategy::EconomicPosture::InvestExperience: return "INVEST_EXPERIENCE";
                        case strategy::EconomicPosture::RollForUpgrades: return "ROLL_FOR_UPGRADES";
                        case strategy::EconomicPosture::StabilizeBoard: return "STABILIZE_BOARD";
                        case strategy::EconomicPosture::EmergencyInvestment: return "EMERGENCY_INVESTMENT";
                    }
                    return "UNKNOWN";
                };
                const auto progression_plan_name = [](strategy::ProgressionPlan plan) {
                    switch (plan) {
                        case strategy::ProgressionPlan::Flexible: return "FLEXIBLE";
                        case strategy::ProgressionPlan::StandardLeveling: return "STANDARD_LEVELING";
                        case strategy::ProgressionPlan::LevelToEight: return "LEVEL_TO_EIGHT";
                        case strategy::ProgressionPlan::LevelToNine: return "LEVEL_TO_NINE";
                        case strategy::ProgressionPlan::RerollForThreeStar: return "REROLL_FOR_THREE_STAR";
                    }
                    return "UNKNOWN";
                };
                const auto strategic_reason_name = [](strategy::StrategicReason reason) {
                    switch (reason) {
                        case strategy::StrategicReason::None: return "NONE";
                        case strategy::StrategicReason::BoardAdvantage: return "BOARD_ADVANTAGE";
                        case strategy::StrategicReason::BoardDeficit: return "BOARD_DEFICIT";
                        case strategy::StrategicReason::SurvivalPressure: return "SURVIVAL_PRESSURE";
                        case strategy::StrategicReason::ProgressionTiming: return "PROGRESSION_TIMING";
                        case strategy::StrategicReason::UpgradeOpportunity: return "UPGRADE_OPPORTUNITY";
                        case strategy::StrategicReason::AnchorOpportunity: return "ANCHOR_OPPORTUNITY";
                        case strategy::StrategicReason::Contestation: return "CONTESTATION";
                        case strategy::StrategicReason::ItemAlignment: return "ITEM_ALIGNMENT";
                        case strategy::StrategicReason::TransitionCost: return "TRANSITION_COST";
                        case strategy::StrategicReason::EconomyConstraint: return "ECONOMY_CONSTRAINT";
                        case strategy::StrategicReason::InsufficientEvidence: return "INSUFFICIENT_EVIDENCE";
                    }
                    return "UNKNOWN";
                };
                diagnostic_json["economic_controller_decision"] = {
                    {"schema_version", 1},
                    {"status", economic_status},
                    {"identity", {
                        {"engine_match_id", evidence_context.match_id},
                        {"player_id", evidence_context.player_id},
                        {"round", evidence_context.round},
                        {"sequence", evidence_context.sequence},
                        {"composition_id", active ? active->candidate.composition_id : std::string{}},
                        {"composition_version", active ? active->version : 0}
                    }},
                    {"decision", {
                        {"posture", economic_decision.sufficient_evidence
                            ? nlohmann::json(economic_posture_name(economic_decision.posture))
                            : nlohmann::json(nullptr)},
                        {"posture_code", economic_decision.sufficient_evidence
                            ? nlohmann::json(static_cast<int>(economic_decision.posture))
                            : nlohmann::json(nullptr)},
                        {"reason_code", static_cast<int>(economic_decision.reason)},
                        {"reason", strategic_reason_name(economic_decision.reason)},
                        {"sufficient_evidence", economic_decision.sufficient_evidence},
                        {"confidence_not_probability", economic_decision.confidence},
                        {"survival_pressure", economic_decision.survival_pressure},
                        {"board_pressure", economic_decision.board_pressure},
                        {"economy_pressure", economic_decision.economy_pressure},
                        {"shadow_only", economic_decision.shadow_only},
                        {"evidence_used", economic_decision.evidence_used},
                        {"evidence_missing", economic_decision.evidence_missing},
                        {"evidence_invalid", economic_decision.evidence_invalid}
                    }},
                    {"input", {
                        {"hp", optional_evidence_value(planner_input.evidence.hp, planner_input.hp)},
                        {"gold", optional_evidence_value(planner_input.evidence.gold, planner_input.gold)},
                        {"level", optional_evidence_value(planner_input.evidence.level, planner_input.level)},
                        {"xp", optional_evidence_value(planner_input.evidence.xp, planner_input.xp)},
                        {"xp_to_next", optional_evidence_value(planner_input.evidence.xp_to_next, planner_input.xp_to_next)},
                        {"interest_if_resolved_now", optional_evidence_value(
                            planner_input.evidence.interest_if_resolved_now, planner_input.interest_if_resolved_now)},
                        {"win_streak", optional_evidence_value(planner_input.evidence.streaks, planner_input.win_streak)},
                        {"loss_streak", optional_evidence_value(planner_input.evidence.streaks, planner_input.loss_streak)},
                        {"board_power", optional_evidence_value(planner_input.evidence.board_power, planner_input.board_power)},
                        {"relative_board_power", optional_evidence_value(
                            planner_input.evidence.relative_board_power, planner_input.relative_board_power)},
                        {"projected_next_round_income", optional_evidence_value(
                            planner_input.evidence.projected_next_round_income, planner_input.projected_next_round_income)},
                        {"estimated_incoming_damage", optional_evidence_value(
                            planner_input.evidence.estimated_incoming_damage, planner_input.estimated_incoming_damage)},
                        {"elimination_risk", optional_evidence_value(
                            planner_input.evidence.elimination_risk, planner_input.elimination_risk)},
                        {"progression_plan", optional_evidence_value(
                            planner_input.evidence.progression_plan, static_cast<int>(planner_input.progression_plan))},
                        {"progression_plan_name", optional_evidence_value(
                            planner_input.evidence.progression_plan, progression_plan_name(planner_input.progression_plan))},
                        {"stage", optional_evidence_value(planner_input.evidence.stage, planner_input.stage)},
                        {"evidence_availability", {
                            {"hp", planner_input.evidence.hp},
                            {"gold", planner_input.evidence.gold},
                            {"level", planner_input.evidence.level},
                            {"xp", planner_input.evidence.xp},
                            {"xp_to_next", planner_input.evidence.xp_to_next},
                            {"interest_if_resolved_now", planner_input.evidence.interest_if_resolved_now},
                            {"streaks", planner_input.evidence.streaks},
                            {"board_power", planner_input.evidence.board_power},
                            {"relative_board_power", planner_input.evidence.relative_board_power},
                            {"projected_next_round_income", planner_input.evidence.projected_next_round_income},
                            {"estimated_incoming_damage", planner_input.evidence.estimated_incoming_damage},
                            {"elimination_risk", planner_input.evidence.elimination_risk},
                            {"progression_plan", planner_input.evidence.progression_plan},
                            {"current_direction", planner_input.evidence.current_direction},
                            {"stage", planner_input.evidence.stage}
                        }},
                        {"input_sources", {
                            {"hp", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"gold", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"level", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"xp", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"xp_to_next", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"interest_if_resolved_now", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"win_streak", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"loss_streak", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"board_power", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"relative_board_power", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 0}}},
                            {"projected_next_round_income", {{"source", "StrategicSharedContext"}, {"horizon_rounds", 1}}},
                            {"estimated_incoming_damage", {
                                {"source", planner_input.incoming_damage_source},
                                {"horizon_rounds", planner_input.combat_evidence_horizon_rounds},
                                {"uncertainty", planner_input.combat_evidence_uncertainty}
                            }},
                            {"elimination_risk", {
                                {"source", planner_input.elimination_risk_source},
                                {"horizon_rounds", planner_input.combat_evidence_horizon_rounds},
                                {"uncertainty", planner_input.combat_evidence_uncertainty}
                            }},
                            {"progression_plan", {{"source", "StrategicSharedContext"}, {"horizon_rounds", nullptr}}}
                        }},
                        {"combat_provenance", {
                            {"incoming_damage_source", planner_input.incoming_damage_source},
                            {"elimination_risk_source", planner_input.elimination_risk_source},
                            {"horizon_rounds", planner_input.combat_evidence_horizon_rounds},
                            {"sequence", planner_input.combat_evidence_sequence},
                            {"uncertainty", planner_input.combat_evidence_uncertainty},
                            {"calibration_protocol_id", planner_input.combat_calibration_protocol_id},
                            {"calibration_report_sha256", planner_input.combat_calibration_report_sha256},
                            {"dataset_version", planner_input.combat_dataset_version},
                            {"replay_artifact_ids", planner_input.combat_replay_artifact_ids}
                        }}
                    }}
                };
                runtime.mark_stage(
                    "strategic_evidence_context", "completed",
                    evidence_context.quality_reason, active);
                runtime.mark_stage(
                    "strategic_planner", "completed",
                    strategic_decision.decision_path_reason, active);
                runtime.mark_stage(
                    "economic_controller", economic_status,
                    economic_decision.evidence_missing.empty()
                        ? "economic_evaluation_completed"
                        : "missing_evidence:" + nlohmann::json(economic_decision.evidence_missing).dump(),
                    active);
                runtime.mark_stage(
                    "context_bridge", ci::context_bridge_quality_name(context_bridge.metadata.quality),
                    context_bridge.metadata.reason, active);


                // Preserve the exact native StrategicPlanner result and the
                // post-evaluation commitment state. This is diagnostic-only:
                // no planner is re-run and no recommendation feeds PPO.
                const auto strategic_quality_name = [](strategy::StrategicEvidenceQuality quality) {
                    switch (quality) {
                        case strategy::StrategicEvidenceQuality::Complete: return "complete";
                        case strategy::StrategicEvidenceQuality::Partial: return "partial";
                        case strategy::StrategicEvidenceQuality::Missing: return "missing";
                        case strategy::StrategicEvidenceQuality::Stale: return "stale";
                        case strategy::StrategicEvidenceQuality::Incompatible: return "incompatible";
                    }
                    return "unknown";
                };
                const auto strategic_status = [&]() {
                    if (strategic_decision.composition_decision ==
                        strategy::CompositionDecision::InsufficientEvidence)
                        return "insufficient_evidence";
                    switch (evidence_context.quality) {
                        case strategy::StrategicEvidenceQuality::Complete:
                        case strategy::StrategicEvidenceQuality::Partial: return "available";
                        case strategy::StrategicEvidenceQuality::Missing: return "insufficient_evidence";
                        case strategy::StrategicEvidenceQuality::Stale: return "stale";
                        case strategy::StrategicEvidenceQuality::Incompatible: return "invalid";
                    }
                    return "not_evaluated";
                };
                nlohmann::json owned_unit_inputs = nlohmann::json::array();
                for (const auto& unit : planner_input.owned_units) {
                    owned_unit_inputs.push_back({
                        {"champion_id", unit.champion_id},
                        {"champion_key", unit.champion_key},
                        {"cost", unit.cost},
                        {"star", unit.star},
                        {"copies_owned", unit.copies_owned},
                        {"copies_by_star", unit.copies_by_star},
                        {"on_board", unit.on_board},
                        {"on_bench", unit.on_bench},
                        {"is_core", unit.is_core},
                        {"board_contribution_available", unit.board_contribution_available},
                        {"board_contribution", optional_evidence_value(unit.board_contribution_available, unit.board_contribution)},
                        {"composition_fit", unit.composition_fit},
                        {"item_fit_available", unit.item_fit_available},
                        {"item_fit", optional_evidence_value(unit.item_fit_available, unit.item_fit)},
                        {"item_fit_source", unit.item_fit_source},
                        {"item_fit_uncertainty", unit.item_fit_uncertainty},
                        {"traits", unit.traits}
                    });
                }
                nlohmann::json anchor_candidate_inputs = nlohmann::json::array();
                for (const auto& candidate : planner_input.anchor_candidates) {
                    anchor_candidate_inputs.push_back({
                        {"champion_id", candidate.unit.champion_id},
                        {"target_composition_direction", candidate.target_composition_direction},
                        {"composition_identity", candidate.composition_identity},
                        {"candidate_unit_ids", candidate.candidate_unit_ids},
                        {"main_carry_id", candidate.main_carry_id},
                        {"candidate_traits", candidate.candidate_traits},
                        {"evidence", candidate.evidence},
                        {"anchor_value", candidate.anchor_value},
                        {"transition_cost", candidate.transition_cost},
                        {"contestation", candidate.contestation},
                        {"reusable_owned_units", candidate.reusable_owned_units},
                        {"shop_available", candidate.shop_available},
                        {"unit", {
                            {"cost", candidate.unit.cost},
                            {"star", candidate.unit.star},
                            {"copies_owned", candidate.unit.copies_owned},
                            {"on_board", candidate.unit.on_board},
                            {"on_bench", candidate.unit.on_bench},
                            {"is_core", candidate.unit.is_core},
                            {"board_contribution_available", candidate.unit.board_contribution_available},
                            {"board_contribution", optional_evidence_value(
                                candidate.unit.board_contribution_available, candidate.unit.board_contribution)},
                            {"composition_fit", candidate.unit.composition_fit},
                            {"item_fit_available", candidate.unit.item_fit_available},
                            {"item_fit", optional_evidence_value(
                                candidate.unit.item_fit_available, candidate.unit.item_fit)},
                            {"item_fit_source", candidate.unit.item_fit_source},
                            {"item_fit_uncertainty", candidate.unit.item_fit_uncertainty},
                            {"traits", candidate.unit.traits}
                        }}
                    });
                }
                nlohmann::json planner_provenance = nlohmann::json::array();
                for (const auto& item : evidence_context.provenance) {
                    planner_provenance.push_back({
                        {"field", item.field},
                        {"source", item.source},
                        {"reason", item.reason}
                    });
                }
                nlohmann::json planner_input_context = {
                    {"schema_version", evidence_context.schema_version},
                    {"match_id", evidence_context.match_id},
                    {"player_id", evidence_context.player_id},
                    {"round", evidence_context.round},
                    {"sequence", evidence_context.sequence},
                    {"quality", strategic_quality_name(evidence_context.quality)},
                    {"quality_reason", evidence_context.quality_reason},
                    {"direction", evidence_context.proposed_or_confirmed_direction},
                    {"direction_identity", evidence_context.direction_identity},
                    {"direction_source", evidence_context.direction_source},
                    {"focus_traits", evidence_context.derived_focus_traits},
                    {"provenance", planner_provenance},
                    {"planner_context", {
                        {"alive", planner_input.alive},
                        {"stage", optional_evidence_value(planner_input.evidence.stage, planner_input.stage)},
                        {"hp", optional_evidence_value(planner_input.evidence.hp, planner_input.hp)},
                        {"gold", optional_evidence_value(planner_input.evidence.gold, planner_input.gold)},
                        {"level", optional_evidence_value(planner_input.evidence.level, planner_input.level)},
                        {"xp", optional_evidence_value(planner_input.evidence.xp, planner_input.xp)},
                        {"xp_to_next", optional_evidence_value(planner_input.evidence.xp_to_next, planner_input.xp_to_next)},
                        {"interest_if_resolved_now", optional_evidence_value(
                            planner_input.evidence.interest_if_resolved_now, planner_input.interest_if_resolved_now)},
                        {"progression_plan", optional_evidence_value(
                            planner_input.evidence.progression_plan, static_cast<int>(planner_input.progression_plan))},
                        {"progression_plan_name", optional_evidence_value(
                            planner_input.evidence.progression_plan, progression_plan_name(planner_input.progression_plan))},
                        {"win_streak", optional_evidence_value(planner_input.evidence.streaks, planner_input.win_streak)},
                        {"loss_streak", optional_evidence_value(planner_input.evidence.streaks, planner_input.loss_streak)},
                        {"board_power", optional_evidence_value(planner_input.evidence.board_power, planner_input.board_power)},
                        {"relative_board_power", optional_evidence_value(
                            planner_input.evidence.relative_board_power, planner_input.relative_board_power)},
                        {"current_direction_score", optional_evidence_value(
                            planner_input.evidence.current_direction, planner_input.current_direction_score)},
                        {"current_direction_viable", optional_evidence_value(
                            planner_input.evidence.current_direction, planner_input.current_direction_viable)},
                        {"current_composition_direction", planner_input.current_composition_direction},
                        {"current_composition_focus", planner_input.current_composition_focus},
                        {"current_core_traits", planner_input.current_core_traits},
                        {"composition_locked", planner_input.composition_locked},
                        {"evidence_availability", {
                            {"hp", planner_input.evidence.hp}, {"gold", planner_input.evidence.gold},
                            {"level", planner_input.evidence.level}, {"xp", planner_input.evidence.xp},
                            {"xp_to_next", planner_input.evidence.xp_to_next},
                            {"interest_if_resolved_now", planner_input.evidence.interest_if_resolved_now},
                            {"streaks", planner_input.evidence.streaks},
                            {"board_power", planner_input.evidence.board_power},
                            {"relative_board_power", planner_input.evidence.relative_board_power},
                            {"projected_next_round_income", planner_input.evidence.projected_next_round_income},
                            {"estimated_incoming_damage", planner_input.evidence.estimated_incoming_damage},
                            {"elimination_risk", planner_input.evidence.elimination_risk},
                            {"progression_plan", planner_input.evidence.progression_plan},
                            {"current_direction", planner_input.evidence.current_direction},
                            {"stage", planner_input.evidence.stage}
                        }},
                        {"candidate_generation", {
                            {"anchors_considered", planner_input.candidate_generation.anchors_considered},
                            {"rejected_cost_below_four", planner_input.candidate_generation.rejected_cost_below_four},
                            {"rejected_missing_champion_definition", planner_input.candidate_generation.rejected_missing_champion_definition},
                            {"rejected_empty_trait", planner_input.candidate_generation.rejected_empty_trait},
                            {"rejected_duplicate_direction", planner_input.candidate_generation.rejected_duplicate_direction},
                            {"rejected_direction_limit", planner_input.candidate_generation.rejected_direction_limit},
                            {"rejected_empty_plan", planner_input.candidate_generation.rejected_empty_plan},
                            {"rejected_anchor_not_in_plan", planner_input.candidate_generation.rejected_anchor_not_in_plan},
                            {"candidates_generated", planner_input.candidate_generation.candidates_generated},
                            {"no_candidate_reason", planner_input.candidate_generation.no_candidate_reason}
                        }},
                        {"owned_units", owned_unit_inputs},
                        {"anchor_candidates", anchor_candidate_inputs},
                    }}
                };

                nlohmann::json strategic_candidates = nlohmann::json::array();
                for (const auto& candidate : strategic_decision.candidate_diagnostics) {
                    strategic_candidates.push_back({
                        {"champion_id", candidate.champion_id},
                        {"target_composition_direction", candidate.target_composition_direction},
                        {"score", candidate.score},
                        {"accepted", candidate.accepted},
                        {"evaluation_reason", candidate.evaluation_reason},
                        {"composition_identity", candidate.composition_identity},
                        {"candidate_unit_ids", candidate.candidate_unit_ids},
                        {"main_carry_id", candidate.main_carry_id},
                        {"candidate_traits", candidate.candidate_traits},
                        {"evidence", candidate.evidence}
                    });
                }
                nlohmann::json strategic_provenance = nlohmann::json::array();
                for (const auto& item : evidence_context.provenance) {
                    strategic_provenance.push_back({
                        {"field", item.field}, {"source", item.source}, {"reason", item.reason}
                    });
                }
                diagnostic_json["strategic_planner_decision"] = {
                    {"schema_version", 1},
                    {"status", strategic_status()},
                    {"identity", {
                        {"engine_match_id", evidence_context.match_id},
                        {"player_id", evidence_context.player_id},
                        {"round", evidence_context.round},
                        {"sequence", evidence_context.sequence},
                        {"composition_id", active ? active->candidate.composition_id : std::string{}},
                        {"composition_version", active ? active->version : 0}
                    }},
                    {"evidence", {
                        {"schema_version", evidence_context.schema_version},
                        {"quality", strategic_quality_name(evidence_context.quality)},
                        {"quality_code", static_cast<int>(evidence_context.quality)},
                        {"quality_reason", evidence_context.quality_reason},
                        {"direction", evidence_context.proposed_or_confirmed_direction},
                        {"direction_identity", evidence_context.direction_identity},
                        {"direction_source", evidence_context.direction_source},
                        {"focus_traits", evidence_context.derived_focus_traits},
                        {"provenance", strategic_provenance}
                    }},
                    {"decision", {
                        {"composition_decision", static_cast<int>(strategic_decision.composition_decision)},
                        {"progression", static_cast<int>(strategic_decision.progression)},
                        {"economic_posture", static_cast<int>(strategic_decision.economic_posture)},
                        {"reason", static_cast<int>(strategic_decision.reason)},
                        {"target_composition_direction", strategic_decision.target_composition_direction},
                        {"preserve_unit_ids", strategic_decision.preserve_unit_ids},
                        {"replaceable_unit_ids", strategic_decision.replaceable_unit_ids},
                        {"anchor_champion_id", strategic_decision.anchor_champion_id},
                        {"confidence_not_probability", strategic_decision.confidence},
                        {"estimated_transition_cost", strategic_decision.estimated_transition_cost},
                        {"decision_path_reason", strategic_decision.decision_path_reason},
                        {"current_direction_score", strategic_decision.current_direction_score},
                        {"best_anchor_score", strategic_decision.best_anchor_score},
                        {"alternative_advantage", strategic_decision.alternative_advantage},
                        {"minimum_adapt_advantage", strategic_decision.minimum_adapt_advantage},
                        {"required_pivot_advantage", strategic_decision.required_pivot_advantage},
                        {"anchor_confidence", strategic_decision.anchor_confidence},
                        {"current_direction_confidence", strategic_decision.current_direction_confidence},
                        {"current_direction_viable", strategic_decision.current_direction_viable},
                        {"has_anchor_candidate", strategic_decision.has_anchor_candidate},
                        {"shadow_only", strategic_decision.shadow_only},
                        {"candidate_generation", {
                            {"anchors_considered", strategic_decision.candidate_generation.anchors_considered},
                            {"rejected_cost_below_four", strategic_decision.candidate_generation.rejected_cost_below_four},
                            {"rejected_missing_champion_definition", strategic_decision.candidate_generation.rejected_missing_champion_definition},
                            {"rejected_empty_trait", strategic_decision.candidate_generation.rejected_empty_trait},
                            {"rejected_duplicate_direction", strategic_decision.candidate_generation.rejected_duplicate_direction},
                            {"rejected_direction_limit", strategic_decision.candidate_generation.rejected_direction_limit},
                            {"rejected_empty_plan", strategic_decision.candidate_generation.rejected_empty_plan},
                            {"rejected_anchor_not_in_plan", strategic_decision.candidate_generation.rejected_anchor_not_in_plan},
                            {"candidates_generated", strategic_decision.candidate_generation.candidates_generated},
                            {"no_candidate_reason", strategic_decision.candidate_generation.no_candidate_reason}
                        }},
                        {"candidate_diagnostics", strategic_candidates}
                    }},
                    {"commitment_after_evaluation", {
                        {"progression", static_cast<int>(diagnostic_commitment.progression)},
                        {"composition_direction", diagnostic_commitment.composition_direction},
                        {"selected_round", diagnostic_commitment.selected_round},
                        {"last_review_round", diagnostic_commitment.last_review_round},
                        {"selection_reason", static_cast<int>(diagnostic_commitment.selection_reason)},
                        {"revision_condition", static_cast<int>(diagnostic_commitment.revision_condition)},
                        {"confidence_not_probability", diagnostic_commitment.confidence},
                        {"consecutive_reviews", diagnostic_commitment.consecutive_reviews},
                        {"candidate_composition_direction", diagnostic_commitment.candidate_composition_direction},
                        {"candidate_anchor_id", diagnostic_commitment.candidate_anchor_id},
                        {"candidate_score", diagnostic_commitment.candidate_score}
                    }}
                };
                diagnostic_json["strategic_planner_decision"]["input_context"] =
                    std::move(planner_input_context);
                diagnostic_json["producer_lifecycle"] = {
                    {"schema_version", 1},
                    {"strategic_planner", {
                        {"invoked", true}, {"emitted", true},
                        {"available", strategic_status() == std::string("available")},
                        {"quality", strategic_quality_name(evidence_context.quality)},
                        {"status", strategic_status()},
                        {"reason", strategic_decision.decision_path_reason}
                    }},
                    {"economic_controller", {
                        {"invoked", true}, {"emitted", true},
                        {"available", economic_decision.sufficient_evidence},
                        {"quality", economic_decision.sufficient_evidence ? "valid" :
                            (!economic_decision.evidence_invalid.empty() ? "invalid" : "partial")},
                        {"status", economic_status},
                        {"reason", economic_decision.evidence_missing.empty()
                            ? "economic_evaluation_completed"
                            : "insufficient_or_missing_evidence"}
                    }},
                    {"context_bridge", {
                        {"invoked", true}, {"emitted", true},
                        {"quality", ci::context_bridge_quality_name(context_bridge.metadata.quality)},
                        {"reason", context_bridge.metadata.reason}
                    }},
                    {"persistence", {
                        {"runtime_buffer", "append_pending"},
                        {"session_artifact", "pending_export"}
                    }}
                };
                diagnostic_json["player_id"] = static_cast<std::int32_t>(i);
                diagnostic_json["timestamp_unix_ms"] = diagnostic_timestamp_unix_ms;
                diagnostic_json["engine_match_id"] = episode_id;
                diagnostic_json["sequence"] = composition_intelligence_sequence + 1;
                diagnostic_json["catalog_diagnostics"] = composition_intelligence_catalog_diagnostics;
                diagnostic_json["native_source_diagnostics"] =
                    composition_intelligence_native_diagnostics[i];
                diagnostic_json["source_candidate_counts"] = {
                    {"opgg", composition_intelligence_candidates.size()},
                    {"native", composition_intelligence_native_candidates[i].size()}
                };
                if (runtime.append_snapshot(std::move(diagnostic_json)))
                    ++composition_intelligence_sequence;
                }
            }
            } catch (const std::exception& error) {
                strategic_refresh_failure_reasons[i] =
                    std::string("composition_intelligence_refresh_exception: ") + error.what();
                auto& failed_runtime = composition_intelligence_players[i];
                failed_runtime.planner_outputs_valid = false;
                if (composition_diagnostics_debug)
                    failed_runtime.mark_stage("runtime", "failed", error.what());
                if (composition_diagnostics_enabled) {
                    nlohmann::json failed = {
                        {"schema_version", 1},
                        {"sequence", composition_intelligence_sequence + 1},
                        {"round", static_cast<std::uint32_t>(current_round)},
                        {"composition_id", ""},
                        {"composition_version", 0},
                        {"stale", true},
                        {"stale_reason", std::string("native_strategic_runtime_exception: ") + error.what()},
                        {"player_id", static_cast<std::int32_t>(i)},
                        {"diagnostics", {{"runtime_error", error.what()}}},
                        {"catalog_diagnostics", composition_intelligence_catalog_diagnostics}
                    };
                    if (failed_runtime.append_snapshot(std::move(failed)))
                        ++composition_intelligence_sequence;
                }
            }
            }
            }


        }, [this, i]() noexcept {
            strategic_refresh_failure_reasons[i] =
                "composition_intelligence_refresh_exception: unknown";
            composition_intelligence_players[i].planner_outputs_valid = false;
        });
        (void)native_evaluation_completed;
        // END READ-ONLY STRATEGIC EVALUATION BOUNDARY.




    }

    void sync_player_economy(std::size_t player_index) {
        if (player_index >= kPlayersPerLobby) {
            throw std::out_of_range(
                "Indice de jogador invalido ao sincronizar economia."
            );
        }

        const auto& economy = player_envs[player_index].economy;
        auto& player = player_envs[player_index].info;

        player.gold = economy.gold;
        player.level = economy.level;
        player.xp = economy.xp;
    }

    bool all_alive_players_finished_round() const {
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (player_envs[i].info.alive && !round_finished[i]) {
                return false;
            }
        }
        return true;
    }

    void mark_round_completion(std::size_t player_index) {
        if (!player_envs[player_index].info.alive) {
            return;
        }

        ++round_actions[player_index];
        if (round_actions[player_index] >= kMaxActionsPerRound) {
            round_finished[player_index] = true;
        }
    }

    void reset_round_completion() {
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (player_envs[i].info.alive) {
                round_actions[i] = 0;
                player_envs[i].actions_taken_this_round = 0;
                round_finished[i] = false;
            } else {
                round_finished[i] = true;
            }
        }
    }

    // Converte a formação atual da lobby para a entrada da engine de combate.
    // A engine de combate permanece independente: recebe equipes e devolve o resultado.
    void append_combat_team(
        std::size_t player_index,
        UnitTeam team,
        CombatTeam& output,
        int& next_unit_id
    ) const {
        output.team = team;
        output.player_id = static_cast<std::int32_t>(player_index);
        output.player_hp = player_envs[player_index].info.hp;

        // Build team-wide trait counts once, including emblems. Counts are
        // unique per champion instance, matching lobby breakpoint semantics.
        std::unordered_map<std::string, int> combat_trait_counts;
        for (const auto& candidate : player_envs[player_index].board) {
            if (!candidate) continue;
            const auto* candidate_def = catalog->find_by_id(candidate->champion_internal_id);
            if (!candidate_def) continue;
            std::unordered_set<std::string> candidate_traits(
                candidate_def->traits.begin(), candidate_def->traits.end());
            for (const auto& item : candidate->items) {
                if (!item.grants_trait.empty()) candidate_traits.insert(item.grants_trait);
            }
            for (const auto& trait : candidate_traits) ++combat_trait_counts[trait];
        }

        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            if (!player_envs[player_index].board[slot]) {
                continue;
            }

            const auto& instance = *player_envs[player_index].board[slot];
            const auto* definition =
                catalog->find_by_id(instance.champion_internal_id);
            if (!definition) {
                continue;
            }

            const auto& stats = definition->stats;
            const auto& profile = definition->combat_profile;

            CombatUnit unit{};
            // Same deterministic sequential IDs as TFTLobby._build_cpp_combat_input().
            unit.id = next_unit_id++;
            unit.source_unit_uuid = instance.uuid;
            unit.provenance.identity = "observed:player_board_unit_uuid";
            unit.api_name = definition->api_name;
            unit.name = definition->name;
            // Preserve catalog ability identity/description/level variables,
            // but leave simulator completeness false until an authoritative
            // generic mapping or champion script is actually available.
            unit.ability.name = definition->ability.name;
            unit.ability.description = definition->ability.description;
            for (const auto& source_variable : definition->ability.variables) {
                CombatAbilityVariable variable;
                variable.name = source_variable.name;
                variable.values = source_variable.values;
                unit.ability.variables.push_back(std::move(variable));
            }
            unit.star = std::clamp(instance.star, 1, 3);
            unit.provenance.star = "observed:player_board_instance";
            unit.team = team;

            const auto role_value = std::clamp(profile.role, 0, 4);
            unit.role = static_cast<UnitRole>(role_value);
            unit.provenance.role = "catalog:champion_combat_profile";

            unit.position.x = static_cast<int>(slot % 7);
            unit.position.y = static_cast<int>(slot / 7);
            // Os tabuleiros ficam frente a frente durante o combate.
            if (team == UnitTeam::PLAYER_B) {
                // Python mirrors columns (x), not rows (y), for team B.
                unit.position.x = 6 - unit.position.x;
            }
            unit.source_board_position = static_cast<int>(slot);
            unit.provenance.position = "observed:player_board_slot";

            const double max_hp =
                profile.max_hp > 0.0 ? profile.max_hp : stats.max_hp;
            unit.max_hp = static_cast<float>(std::max(1.0, max_hp > 0.0 ? max_hp : 100.0));
            unit.hp = unit.max_hp;
            unit.provenance.max_hp = profile.max_hp > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.max_hp > 0.0 ? "catalog:champion_base_stats" : "engine_fallback");
            unit.provenance.hp = "derived:combat_start_full_health_from_max_hp";

            const double attack_damage =
                profile.attack_damage > 0.0
                    ? profile.attack_damage
                    : stats.attack_damage;
            // Match TFTLobby._build_cpp_combat_input() fallbacks.
            unit.attack_damage = static_cast<float>(
                std::max(1.0, attack_damage > 0.0 ? attack_damage : 30.0));
            unit.provenance.attack_damage = profile.attack_damage > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.attack_damage > 0.0 ? "catalog:champion_base_stats" : "engine_fallback");

            const double attack_speed =
                profile.attack_speed > 0.0
                    ? profile.attack_speed
                    : stats.attack_speed;
            unit.attack_speed = static_cast<float>(
                std::max(0.1, attack_speed > 0.0 ? attack_speed : 1.0));
            unit.provenance.attack_speed = profile.attack_speed > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.attack_speed > 0.0 ? "catalog:champion_base_stats" : "engine_fallback");

            const double attack_range =
                profile.attack_range > 0.0
                    ? profile.attack_range
                    : stats.attack_range;
            unit.attack_range = static_cast<float>(
                std::max(1.0, attack_range > 0.0 ? attack_range : 1.0));
            unit.provenance.attack_range = profile.attack_range > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.attack_range > 0.0 ? "catalog:champion_base_stats" : "engine_fallback");

            unit.armor = static_cast<float>(
                profile.armor > 0.0 ? profile.armor : stats.armor);
            unit.provenance.armor = profile.armor > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.armor != 0.0 ? "catalog:champion_base_stats" : "catalog_zero_or_missing");
            unit.magic_resist = static_cast<float>(
                profile.magic_resist > 0.0
                    ? profile.magic_resist
                    : stats.magic_resist);
            unit.provenance.magic_resist = profile.magic_resist > 0.0
                ? "catalog:champion_combat_profile"
                : (stats.magic_resist != 0.0 ? "catalog:champion_base_stats" : "catalog_zero_or_missing");

            unit.items = instance.items;
            unit.provenance.items = "observed:player_board_instance_items";
            unit.provenance.ability = "catalog:ability_name_description_variables_only_mapping_incomplete";
            unit.provenance.mana = "engine_default_not_observed";
            unit.provenance.max_mana = "engine_default_not_catalogued";
            unit.provenance.ability_power = "engine_default_not_catalogued";
            unit.provenance.critical_strike_chance = "engine_default_not_catalogued";
            unit.provenance.critical_strike_damage = "engine_default_not_catalogued";
            unit.provenance.damage_amplification = "engine_default_not_catalogued";
            unit.provenance.damage_reduction = "engine_default_not_catalogued";
            unit.provenance.omnivamp = "engine_default_not_catalogued";

            std::unordered_set<std::string> unit_traits(
                definition->traits.begin(), definition->traits.end());
            for (const auto& item : instance.items) {
                if (!item.grants_trait.empty()) unit_traits.insert(item.grants_trait);
            }
            unit.provenance.traits = "derived:champion_catalog_traits_and_observed_item_grants";
            for (const auto& trait_name : unit_traits) {
                CombatTrait trait;
                trait.api_name = trait_name;
                trait.name = trait_name;
                const auto count = combat_trait_counts.find(trait_name);
                trait.active_count = count == combat_trait_counts.end() ? 0 : count->second;
                trait.active = trait.active_count > 0;
                if (trait_combat_catalog)
                    combat::apply_trait_combat_metadata(trait, *trait_combat_catalog);
                unit.traits.push_back(std::move(trait));
            }

            unit.alive = true;
            unit.can_move = true;
            unit.can_attack = true;
            unit.can_cast = true;

            output.units.push_back(std::move(unit));
        }
    }

    void return_eliminated_player_units(
        std::size_t player_index, std::vector<std::string>& events
    ) {
        auto& player = player_envs[player_index];
        if (player.shop) player.shop->return_current_shop();
        if (player.item_engine && player.item_engine->retire_all_owned_state()) {
            const auto& retired = player.item_engine->retirement_snapshot();
            events.emplace_back(
                "ITEM_OWNERSHIP_RETIRED: player=" + std::to_string(player_index) +
                ", components=" + std::to_string(retired.components.size()) +
                ", inventory=" + std::to_string(retired.inventory.size()) +
                ", equipped=" + std::to_string(retired.equipped.size()) +
                ", pending_anvils=" + std::to_string(retired.pending_anvils.size()));
        }

        auto return_unit_copies = [this](const std::optional<UnitInstance>& unit) {
            if (!unit) return;
            for (std::int32_t copy = 0; copy < star_copies(unit->star); ++copy)
                (void)pool->give_back(unit->champion_internal_id);
        };
        for (auto& unit : player_envs[player_index].board) {
            return_unit_copies(unit);
            unit.reset();
        }
        for (auto& unit : player_envs[player_index].bench) {
            return_unit_copies(unit);
            unit.reset();
        }
        register_position_state(player_index);
    }

    void eliminate_players(std::vector<std::string>& events) {
        // Python define as colocações após todos os combates, em ordem de ID.
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            auto& player = player_envs[i].info;
            if (!player.alive || player.hp > 0.0f) continue;
            player.hp = 0.0f;
            player.alive = false;
            player.eliminated = true;
            player.placement = alive_players;
            ranking.push_back(static_cast<std::int32_t>(i));
            --alive_players;
            round_finished[i] = true;
            return_eliminated_player_units(i, events);
            events.emplace_back("ELIMINATED: jogador " + std::to_string(i));
        }
    }

    void finish_if_one_player_left() {
        if (alive_players > 1) return;
        done = true;
        winner_id.reset();
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (player_envs[i].info.alive) {
                winner_id = static_cast<std::int32_t>(i);
                player_envs[i].info.placement = 1;
                if (std::find(ranking.begin(), ranking.end(),
                              static_cast<std::int32_t>(i)) == ranking.end())
                    ranking.insert(ranking.begin(), static_cast<std::int32_t>(i));
                break;
            }
        }
        if (!winner_id && ranking.size() < kPlayersPerLobby) {
            for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
                if (std::find(ranking.begin(), ranking.end(),
                              static_cast<std::int32_t>(i)) == ranking.end()) {
                    player_envs[i].info.placement = static_cast<std::int32_t>(
                        kPlayersPerLobby - ranking.size());
                    ranking.push_back(static_cast<std::int32_t>(i));
                }
            }
        }

        // Public ranking is ordered best-to-worst, matching Python's
        // TFTLobby._finalize_ranking(). Eliminations are appended in the
        // order they happen (worst placement first), so insertion order is
        // not a valid final ranking once the winner is prepended.
        const auto placement_for = [this](std::int32_t player_id) {
            const auto& placement =
                player_envs[static_cast<std::size_t>(player_id)].info.placement;
            return placement.value_or(
                static_cast<std::int32_t>(kPlayersPerLobby + 1));
        };
        std::stable_sort(
            ranking.begin(),
            ranking.end(),
            [&](std::int32_t lhs, std::int32_t rhs) {
                const auto lhs_placement = placement_for(lhs);
                const auto rhs_placement = placement_for(rhs);
                if (lhs_placement != rhs_placement) {
                    return lhs_placement < rhs_placement;
                }
                return lhs < rhs;
            });
    }

    void resolve_combats(
        std::vector<std::string>& events,
        std::array<float, kPlayersPerLobby>& rewards,
        std::array<float, kPlayersPerLobby>& combat_rewards,
        bool capture_combat_snapshot_evidence
    ) {
        std::vector<std::size_t> alive;
        alive.reserve(kPlayersPerLobby);
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            player_envs[i].info.opponent_id.reset();
            player_envs[i].info.matchup_id.clear();
            player_envs[i].info.matchup_side = -1;
            player_envs[i].info.board_transform_id = "unavailable";
            player_envs[i].info.matchup_round = 0;
            player_envs[i].info.matchup_sequence = 0;
            if (player_envs[i].info.alive) alive.push_back(i);
        }
        if (alive.size() < 2) {
            finish_if_one_player_left();
            return;
        }

        std::shuffle(alive.begin(), alive.end(), matchmaking_rng);
        std::vector<std::pair<std::size_t, std::size_t>> matchups;
        for (std::size_t i = 0; i + 1 < alive.size(); i += 2) {
            const auto a = alive[i];
            auto b = alive[i + 1];
            if (alive.size() > 2 && previous_matchups.contains(matchup_key(a, b))) {
                for (std::size_t j = i + 2; j < alive.size(); ++j) {
                    if (!previous_matchups.contains(matchup_key(a, alive[j]))) {
                        std::swap(alive[i + 1], alive[j]);
                        b = alive[i + 1];
                        break;
                    }
                }
            }
            matchups.emplace_back(a, b);
            player_envs[a].info.opponent_id = static_cast<std::int32_t>(b);
            player_envs[b].info.opponent_id = static_cast<std::int32_t>(a);
            const auto matchup_id = std::to_string(episode_id) + ":" +
                std::to_string(round + 1) + ":" + std::to_string(decision_sequence) + ":" +
                std::to_string(std::min(a, b)) + ":" + std::to_string(std::max(a, b));
            auto& side_a = player_envs[a].info;
            auto& side_b = player_envs[b].info;
            side_a.matchup_id = matchup_id;
            side_a.matchup_side = 0;
            side_a.board_transform_id = "identity";
            side_a.matchup_round = round + 1;
            side_a.matchup_sequence = decision_sequence;
            side_b.matchup_id = matchup_id;
            side_b.matchup_side = 1;
            side_b.board_transform_id = "mirror_columns";
            side_b.matchup_round = round + 1;
            side_b.matchup_sequence = decision_sequence;
            previous_matchups.insert(matchup_key(a, b));
        }

        auto apply_damage = [&](std::size_t player_index, std::int32_t damage) {
            auto& player = player_envs[player_index].info;
            if (!player.alive || damage <= 0) return;
            const float applied = std::min(player.hp, static_cast<float>(damage));
            player.hp = std::max(0.0f, player.hp - applied);
            player.damage_taken += applied;
        };

        std::string current_simulation_artifact_id;
        constexpr const char* kSimulationDatasetVersion =
            "native-combat-simulation-input.v1";

        // This is the authoritative environment outcome, not a CombatEngine
        // forecast. Replay infrastructure may persist it and attach immutable
        // artifact/dataset identities later; without those identities it is
        // deliberately ineligible for empirical calibration.
        auto publish_combat_outcome = [&](std::size_t player_index,
                                          std::size_t opponent_index,
                                          std::int32_t attempted_damage,
                                          double hp_before,
                                          double hp_after,
                                          const char* outcome_kind,
                                          const std::string& simulator_version,
                                          const std::string& coverage_status) {
            if (player_index >= kPlayersPerLobby ||
                opponent_index >= kPlayersPerLobby) return;
            const nlohmann::json outcome{
                {"contract_id", "tft.combat-outcome.v1"},
                {"match_id", episode_id},
                {"player_id", static_cast<std::int32_t>(player_index)},
                {"opponent_id", static_cast<std::int32_t>(opponent_index)},
                {"round", round + 1},
                {"decision_sequence", decision_sequence},
                {"strategic_context_sequence", strategic_context_sequences[player_index]},
                {"hp_before", hp_before},
                {"attempted_damage", attempted_damage},
                {"incoming_damage", std::max(0.0, hp_before - hp_after)},
                {"hp_after", hp_after},
                {"outcome_kind", outcome_kind},
                {"simulator_version", simulator_version},
                {"mechanics_coverage_status", coverage_status},
                {"source", "native_lobby_resolved_combat.v1"},
                {"observed", true},
                {"observation_scope", "native_lobby_simulation"},
                {"authoritative_game_replay", false},
                {"simulation_artifact_id", current_simulation_artifact_id.empty()
                    ? nlohmann::json(nullptr) : nlohmann::json(current_simulation_artifact_id)},
                {"simulation_dataset_version", current_simulation_artifact_id.empty()
                    ? nlohmann::json(nullptr) : nlohmann::json(kSimulationDatasetVersion)},
                // Native simulator traces are reproducible diagnostics, not
                // authoritative game replays and never calibration samples.
                {"replay_artifact_id", nullptr},
                {"dataset_version", nullptr},
                {"calibration_eligible", false},
                {"calibration_ineligibility_reason", current_simulation_artifact_id.empty()
                    ? "awaiting_authoritative_replay_artifact"
                    : "native_simulation_trace_is_not_authoritative_game_replay"}
            };
            events.emplace_back("COMBAT_OUTCOME_V1:" + outcome.dump());
        };

        const char* combat_replay_mode_env = std::getenv("TFT_COMBAT_REPLAY_MODE");
        const std::string combat_replay_mode =
            combat_replay_mode_env == nullptr ? "off" : combat_replay_mode_env;
        if (combat_replay_mode != "off" && combat_replay_mode != "audit" &&
            combat_replay_mode != "debug") {
            throw std::invalid_argument(
                "TFT_COMBAT_REPLAY_MODE deve ser off, audit ou debug.");
        }
        const bool combat_replay_enabled = combat_replay_mode != "off";

        for (const auto& [a, b] : matchups) {
            current_simulation_artifact_id.clear();
            const auto matchup_combat_sequence = combat_sequence + 1;
            player_envs[a].info.matchup_sequence = matchup_combat_sequence;
            player_envs[b].info.matchup_sequence = matchup_combat_sequence;
            if (!player_envs[a].info.alive || !player_envs[b].info.alive) continue;
            CombatInput input{};
            std::string combat_coverage_status{"unavailable_not_measured"};
            input.context = CombatContext::PVP;
            // Python TFTLobby sends the lobby seed unchanged for each
            // deterministic combat; unit IDs are sequential across both teams.
            input.seed = seed;
            input.config.seed = seed;
            input.config.board_rows = 4;
            input.config.board_cols = 7;
            input.config.max_duration = 30.0f;
            input.config.max_events = 100000;
            input.config.deterministic = true;
            // Detailed combat traces are opt-in; aggregate CombatUnitResult
            // statistics remain active and continue feeding strategic evidence.
            input.config.record_damage = combat_replay_enabled;
            input.config.record_events = combat_replay_enabled;
            int next_unit_id = 0;
            append_combat_team(a, UnitTeam::PLAYER_A, input.player_a, next_unit_id);
            append_combat_team(b, UnitTeam::PLAYER_B, input.player_b, next_unit_id);
            const auto record_combat_item_inputs = [&](std::size_t player_id,
                                                        const auto& team) {
                for (const auto& unit : team.units) {
                    for (const auto& item : unit.items) {
                        events.emplace_back(
                            "COMBAT_ITEM_INPUT: player=" + std::to_string(player_id) +
                            ", unit_id=" + std::to_string(unit.id) +
                            ", item=" + item.api_name);
                    }
                }
            };
            if (combat_replay_enabled) {
                record_combat_item_inputs(a, input.player_a);
                record_combat_item_inputs(b, input.player_b);
            }

            const bool empty_a = input.player_a.units.empty();
            const bool empty_b = input.player_b.units.empty();
            if (empty_a && empty_b) {
                // Uma partida sem unidades dos dois lados não pode ficar em
                // empate infinito. Não há vencedor nem bônus de streak, mas
                // o dano de rodada ainda avança a partida até a classificação.
                events.emplace_back("COMBAT_DRAW_EMPTY: jogadores " +
                    std::to_string(a) + " e " + std::to_string(b) +
                    "; dano de rodada aplicado aos dois");
                const auto draw_damage = stage_damage(stage);
                combat_coverage_status = "not_applicable_empty_board";
                const double hp_a_before = player_envs[a].info.hp;
                const double hp_b_before = player_envs[b].info.hp;
                apply_damage(a, draw_damage);
                apply_damage(b, draw_damage);
                publish_combat_outcome(a, b, draw_damage, hp_a_before,
                    player_envs[a].info.hp, "empty_board_draw",
                    "not_applicable_empty_board", combat_coverage_status);
                publish_combat_outcome(b, a, draw_damage, hp_b_before,
                    player_envs[b].info.hp, "empty_board_draw",
                    "not_applicable_empty_board", combat_coverage_status);
                sync_player_economy(a);
                sync_player_economy(b);
                continue;
            }

            std::size_t winner = 0, loser = 0;
            std::int32_t winner_survivors = 0;
            std::int32_t loser_survivors = 0;
            if (empty_a || empty_b) {
                combat_coverage_status = "not_applicable_empty_board";
                winner = empty_a ? b : a;
                loser = empty_a ? a : b;
                winner_survivors = static_cast<std::int32_t>(
                    empty_a ? input.player_b.units.size() : input.player_a.units.size());
                events.emplace_back("AUTO_WIN_EMPTY_BOARD: jogador " +
                    std::to_string(winner) + " venceu jogador " + std::to_string(loser));
            } else {
                // Bind the actual matchmaking pair and exact board instances
                // before simulation. This snapshot is observational evidence
                // only; it is not yet a calibrated damage prediction.
                if (episode_id != 0 && decision_sequence != 0) {
                    combat_evidence::CombatSnapshot snapshot;
                    snapshot.match_id = episode_id;
                    snapshot.player_id = static_cast<std::int32_t>(a);
                    snapshot.opponent_id = static_cast<std::int32_t>(b);
                    snapshot.round = round + 1;
                    snapshot.sequence = strategic_context_sequences[a];
                    snapshot.engine_decision_sequence = decision_sequence;
                    snapshot.player_hp = static_cast<double>(player_envs[a].info.hp);
                    snapshot.opponent_hp = static_cast<double>(player_envs[b].info.hp);
                    const auto append_roster_ids = [&](std::size_t player_id,
                                                       const CombatTeam& team,
                                                       std::vector<std::string>& ids,
                                                       bool& complete) {
                        complete = true;
                        for (const auto& combat_unit : team.units) {
                            const auto slot = combat_unit.source_board_position;
                            if (slot < 0 || slot >= static_cast<std::int32_t>(kBoardSlots)) {
                                complete = false;
                                continue;
                            }
                            const auto& instance = player_envs[player_id].board[
                                static_cast<std::size_t>(slot)];
                            if (!instance || instance->uuid.empty()) {
                                complete = false;
                                continue;
                            }
                            ids.push_back(instance->uuid);
                        }
                        complete = complete && ids.size() == team.units.size();
                    };
                    append_roster_ids(a, input.player_a, snapshot.player_unit_ids,
                                      snapshot.player_roster_complete);
                    append_roster_ids(b, input.player_b, snapshot.opponent_unit_ids,
                                      snapshot.opponent_roster_complete);
                    const auto validation =
                        combat_evidence::CombatSnapshotBuilder{}.validate(
                            snapshot, strategic_context_sequences[a]);
                    std::int32_t resolved_opponent = -1;
                    const bool matchup_valid =
                        combat_evidence::MatchupResolver{}.resolve(
                            snapshot, static_cast<std::int32_t>(b), resolved_opponent);
                    const auto projection_snapshot =
                        combat_evidence::CombatProjectionSnapshotBuilder{}.build(
                            snapshot, input, strategic_context_sequences[a]);
                    const bool opponent_sequence_valid =
                        strategic_context_sequences[b] > 0 &&
                        player_decision_sequences[b] > 0;
                    const bool snapshot_valid = validation.valid && matchup_valid &&
                        resolved_opponent == static_cast<std::int32_t>(b) &&
                        projection_snapshot.valid && opponent_sequence_valid;
                    const std::string validation_reason = !validation.valid
                        ? validation.reason
                        : (!matchup_valid || resolved_opponent != static_cast<std::int32_t>(b)
                            ? "actual_opponent_identity_mismatch"
                            : (!projection_snapshot.valid
                                ? projection_snapshot.validation_reason
                                : (!opponent_sequence_valid
                                    ? "opponent_decision_sequence_unavailable" : "valid")));
                    // Preserve the exact immutable CombatInput projection used by
                    // the authoritative simulator. Catalog fallbacks remain explicit
                    // in the serialized values and coverage metadata; they are not
                    // relabeled as raw observed champion stats.
                    const auto serialize_effects = [](const auto& effects) {
                        nlohmann::json serialized = nlohmann::json::array();
                        for (const auto& effect : effects) {
                            serialized.push_back({
                                {"trigger", effect.trigger}, {"operation", effect.operation},
                                {"stat", effect.stat}, {"target", effect.target},
                                {"condition", effect.condition},
                                {"condition_trait", effect.condition_trait},
                                {"stack_key", effect.stack_key},
                                {"damage_type", static_cast<int>(effect.damage_type)},
                                {"value", effect.value}, {"duration", effect.duration},
                                {"interval", effect.interval}, {"delay", effect.delay},
                                {"health_threshold", effect.health_threshold},
                                {"max_stacks", effect.max_stacks},
                                {"min_trait_count", effect.min_trait_count},
                                {"percent_of_max_health", effect.percent_of_max_health},
                                {"percent_of_stat", effect.percent_of_stat}
                            });
                        }
                        return serialized;
                    };
                    const auto serialize_team = [&](const CombatTeam& team) {
                        nlohmann::json units = nlohmann::json::array();
                        for (const auto& unit : team.units) {
                            nlohmann::json items = nlohmann::json::array();
                            for (const auto& item : unit.items) {
                                items.push_back({
                                    {"api_name", item.api_name}, {"name", item.name},
                                    {"effects_complete", item.effects_complete},
                                    {"attack_damage", item.attack_damage},
                                    {"ability_power", item.ability_power},
                                    {"attack_speed", item.attack_speed},
                                    {"critical_strike_chance", item.critical_strike_chance},
                                    {"critical_strike_damage", item.critical_strike_damage},
                                    {"health", item.health}, {"armor", item.armor},
                                    {"magic_resist", item.magic_resist}, {"mana", item.mana},
                                    {"omnivamp", item.omnivamp},
                                    {"damage_amplification", item.damage_amplification},
                                    {"damage_reduction", item.damage_reduction},
                                    {"is_temporary", item.is_temporary},
                                    {"grants_trait", item.grants_trait},
                                    {"effects", serialize_effects(item.effects)},
                                    {"effect_metadata_present", item.effects_complete}
                                });
                            }
                            nlohmann::json traits = nlohmann::json::array();
                            for (const auto& trait : unit.traits) {
                                traits.push_back({
                                    {"api_name", trait.api_name},
                                    {"active", trait.active},
                                    {"active_count", trait.active_count},
                                    {"tier", trait.tier},
                                    {"effects", serialize_effects(trait.effects)},
                                    {"effects_complete", trait.effects_complete},
                                    {"effect_metadata_present", trait.effects_complete}
                                });
                            }
                            const auto& ability = unit.ability;
                            units.push_back({
                                {"engine_unit_id", unit.id},
                                {"unit_uuid", unit.source_unit_uuid},
                                {"api_name", unit.api_name},
                                {"name", unit.name},
                                {"star", unit.star},
                                {"role", static_cast<int>(unit.role)},
                                {"source_board_position", unit.source_board_position},
                                {"source_board_row", unit.source_board_position >= 0 ? unit.source_board_position / 7 : -1},
                                {"source_board_column", unit.source_board_position >= 0 ? unit.source_board_position % 7 : -1},
                                {"combat_x", unit.position.x},
                                {"combat_y", unit.position.y},
                                {"position", {{"x", unit.position.x}, {"y", unit.position.y}}},
                                {"stats", {
                                    {"hp", unit.hp}, {"max_hp", unit.max_hp},
                                    {"mana", unit.mana}, {"max_mana", unit.max_mana},
                                    {"attack_damage", unit.attack_damage},
                                    {"ability_power", unit.ability_power},
                                    {"attack_speed", unit.attack_speed},
                                    {"attack_range", unit.attack_range},
                                    {"critical_strike_chance", unit.critical_strike_chance},
                                    {"critical_strike_damage", unit.critical_strike_damage},
                                    {"armor", unit.armor}, {"magic_resist", unit.magic_resist},
                                    {"damage_amplification", unit.damage_amplification},
                                    {"damage_reduction", unit.damage_reduction},
                                    {"omnivamp", unit.omnivamp}
                                }},
                                {"ability", {
                                    {"api_name", ability.api_name},
                                    {"name", ability.name},
                                    {"description", ability.description},
                                    {"variables", [&]() {
                                        nlohmann::json variables = nlohmann::json::array();
                                        for (const auto& variable : ability.variables)
                                            variables.push_back({
                                                {"name", variable.name},
                                                {"values", variable.values}
                                            });
                                        return variables;
                                    }()},
                                    {"metadata_complete", ability.metadata_complete},
                                    {"mana_cost", ability.mana_cost},
                                    {"initial_mana", ability.initial_mana},
                                    {"target_type", static_cast<int>(ability.target_type)},
                                    {"damage_type", static_cast<int>(ability.damage_type)},
                                    {"base_damage", ability.base_damage},
                                    {"base_healing", ability.base_healing},
                                    {"shield_amount", ability.shield_amount},
                                    {"ability_power_ratio", ability.ability_power_ratio},
                                    {"attack_damage_ratio", ability.attack_damage_ratio},
                                    {"area_radius", ability.area_radius},
                                    {"duration", ability.duration},
                                    {"has_damage", ability.has_damage},
                                    {"has_healing", ability.has_healing},
                                    {"has_shield", ability.has_shield},
                                    {"has_buff", ability.has_buff},
                                    {"has_debuff", ability.has_debuff},
                                    {"has_area_effect", ability.has_area_effect},
                                    {"metadata_present", !ability.name.empty() || !ability.description.empty() || !ability.variables.empty()}
                                }},
                                {"items", std::move(items)},
                                {"traits", std::move(traits)},
                                {"value_provenance", {
                                    {"identity", unit.provenance.identity},
                                    {"star", unit.provenance.star},
                                    {"position", unit.provenance.position},
                                    {"hp", unit.provenance.hp},
                                    {"max_hp", unit.provenance.max_hp},
                                    {"attack_damage", unit.provenance.attack_damage},
                                    {"attack_speed", unit.provenance.attack_speed},
                                    {"attack_range", unit.provenance.attack_range},
                                    {"armor", unit.provenance.armor},
                                    {"magic_resist", unit.provenance.magic_resist},
                                    {"mana", unit.provenance.mana},
                                    {"max_mana", unit.provenance.max_mana},
                                    {"ability_power", unit.provenance.ability_power},
                                    {"critical_strike_chance", unit.provenance.critical_strike_chance},
                                    {"critical_strike_damage", unit.provenance.critical_strike_damage},
                                    {"damage_amplification", unit.provenance.damage_amplification},
                                    {"damage_reduction", unit.provenance.damage_reduction},
                                    {"omnivamp", unit.provenance.omnivamp},
                                    {"role", unit.provenance.role},
                                    {"ability", unit.provenance.ability},
                                    {"items", unit.provenance.items},
                                    {"traits", unit.provenance.traits}
                                }},
                                {"champion_script_metadata_present", ability.metadata_complete}
                            });
                        }
                        return units;
                    };
                    const auto& coverage = projection_snapshot.coverage;
                    const auto coverage_result =
                        combat_evidence::CombatCoverageValidator{}.validate(coverage);
                    combat_coverage_status = coverage_result.status;

                    // Publish exact start-of-combat basic-attack threat coverage
                    // using the same Manhattan metric, nearest-target selection,
                    // and attack-range comparison as CombatEngine::simulate.
                    const auto build_basic_attack_threats = [](
                        const CombatTeam& attackers,
                        const CombatTeam& defenders,
                        std::int32_t attacker_side,
                        const std::string& attacker_transform) {
                        nlohmann::json result = {
                            {"attacker_side", attacker_side},
                            {"attacker_transform_id", attacker_transform},
                            {"distance_metric", "manhattan"},
                            {"range_comparison", "distance <= attack_range"},
                            {"target_selection", "nearest_alive_enemy_then_lowest_engine_unit_id"},
                            {"threats", nlohmann::json::array()},
                            {"threatened_target_slots", nlohmann::json::array()},
                            {"complete", true}
                        };
                        std::set<std::int32_t> threatened_slots;
                        for (const auto& attacker : attackers.units) {
                            const bool attacker_alive = attacker.alive && attacker.hp > 0.0f;
                            const bool origin_valid =
                                !attacker.source_unit_uuid.empty() &&
                                attacker.source_board_position >= 0 &&
                                attacker.source_board_position < static_cast<std::int32_t>(kBoardSlots) &&
                                attacker.position.x >= 0 && attacker.position.x < 7 &&
                                attacker.position.y >= 0 && attacker.position.y < 4;
                            const bool range_valid = std::isfinite(attacker.attack_range) &&
                                attacker.attack_range >= 0.0f;
                            if (!origin_valid || !range_valid) result["complete"] = false;

                            const CombatUnit* selected_target = nullptr;
                            int selected_distance = std::numeric_limits<int>::max();
                            nlohmann::json in_range_targets = nlohmann::json::array();
                            for (const auto& target : defenders.units) {
                                if (!target.alive || target.hp <= 0.0f) continue;
                                const int distance =
                                    std::abs(attacker.position.x - target.position.x) +
                                    std::abs(attacker.position.y - target.position.y);
                                if (selected_target == nullptr || distance < selected_distance ||
                                    (distance == selected_distance && target.id < selected_target->id)) {
                                    selected_target = &target;
                                    selected_distance = distance;
                                }
                                const bool target_position_valid =
                                    target.source_board_position >= 0 &&
                                    target.source_board_position < static_cast<std::int32_t>(kBoardSlots) &&
                                    target.position.x >= 0 && target.position.x < 7 &&
                                    target.position.y >= 0 && target.position.y < 4;
                                if (!target_position_valid) result["complete"] = false;
                                if (attacker_alive && attacker.can_attack && range_valid && target_position_valid &&
                                    static_cast<float>(distance) <= attacker.attack_range) {
                                    in_range_targets.push_back({
                                        {"engine_unit_id", target.id},
                                        {"unit_uuid", target.source_unit_uuid},
                                        {"source_board_slot", target.source_board_position},
                                        {"combat_x", target.position.x},
                                        {"combat_y", target.position.y},
                                        {"distance", distance},
                                        {"attack_range", attacker.attack_range}
                                    });
                                }
                            }

                            const bool selected_target_in_range =
                                attacker_alive && attacker.can_attack && selected_target != nullptr &&
                                range_valid &&
                                static_cast<float>(selected_distance) <= attacker.attack_range;
                            if (selected_target_in_range) {
                                threatened_slots.insert(selected_target->source_board_position);
                            }
                            nlohmann::json selected = nullptr;
                            if (selected_target != nullptr) {
                                selected = {
                                    {"engine_unit_id", selected_target->id},
                                    {"unit_uuid", selected_target->source_unit_uuid},
                                    {"source_board_slot", selected_target->source_board_position},
                                    {"combat_x", selected_target->position.x},
                                    {"combat_y", selected_target->position.y},
                                    {"distance", selected_distance},
                                    {"in_attack_range", selected_target_in_range}
                                };
                            }
                            result["threats"].push_back({
                                {"origin", {
                                    {"engine_unit_id", attacker.id},
                                    {"unit_uuid", attacker.source_unit_uuid},
                                    {"source_board_slot", attacker.source_board_position},
                                    {"combat_x", attacker.position.x},
                                    {"combat_y", attacker.position.y},
                                    {"side", attacker_side},
                                    {"transform_id", attacker_transform}
                                }},
                                {"attack_range", range_valid ? nlohmann::json(attacker.attack_range) : nlohmann::json(nullptr)},
                                {"can_attack", attacker.can_attack},
                                {"selected_target", std::move(selected)},
                                {"in_range_targets", std::move(in_range_targets)},
                                {"status", !origin_valid || !range_valid ? "incomplete_origin_or_range" :
                                    (!attacker_alive ? "attacker_not_alive" :
                                    (!attacker.can_attack ? "cannot_basic_attack" :
                                    (selected_target_in_range ? "selected_target_in_range" :
                                    (selected_target == nullptr ? "no_alive_target" : "selected_target_out_of_range"))))}
                            });
                        }
                        result["threatened_target_slots"] = nlohmann::json::array();
                        for (const auto slot : threatened_slots)
                            result["threatened_target_slots"].push_back(slot);
                        if (attackers.units.empty() || defenders.units.empty())
                            result["complete"] = false;
                        return result;
                    };
                    const auto player_threat_coverage = build_basic_attack_threats(
                        input.player_b, input.player_a, 1, "mirror_columns");
                    const auto opponent_threat_coverage = build_basic_attack_threats(
                        input.player_a, input.player_b, 0, "identity");
                    const bool threat_coverage_complete =
                        snapshot_valid && player_threat_coverage["complete"].get<bool>() &&
                        opponent_threat_coverage["complete"].get<bool>();
                    if (capture_combat_snapshot_evidence) {
                    const nlohmann::json combat_snapshot_event{
                        {"contract_id", "tft.combat-snapshot.v2"},
                        {"match_id", snapshot.match_id},
                        {"player_id", snapshot.player_id},
                        {"opponent_id", snapshot.opponent_id},
                        {"round", snapshot.round},
                        {"phase", "combat"},
                        {"phase_source", "TFTEngine::resolve_combats"},
                        {"decision_sequence", snapshot.engine_decision_sequence},
                        {"combat_sequence", matchup_combat_sequence},
                        {"matchup", {
                            {"contract_id", "tft.matchup-board-orientation"},
                            {"contract_version", 1},
                            {"matchup_id", player_envs[a].info.matchup_id},
                            {"match_id", snapshot.match_id},
                            {"player_id", snapshot.player_id},
                            {"opponent_id", snapshot.opponent_id},
                            {"round", snapshot.round},
                            {"decision_sequence", snapshot.engine_decision_sequence},
                            {"combat_sequence", matchup_combat_sequence},
                            {"player_side", player_envs[a].info.matchup_side},
                            {"opponent_side", player_envs[b].info.matchup_side},
                            {"player_transform_id", player_envs[a].info.board_transform_id},
                            {"opponent_transform_id", player_envs[b].info.board_transform_id},
                            {"orientation_source", "native_random_matchmaking_and_append_combat_team"},
                            {"transform_formula", "x=6-x; y=y for mirrored opponent"},
                            {"threat_coverage_status", threat_coverage_complete ? "complete_basic_attack_start_state" : "incomplete"},
                            {"threat_coverage_complete", threat_coverage_complete},
                            {"threat_coverage_contract_id", "tft.basic-attack-threat-coverage"},
                            {"threat_coverage_contract_version", 1},
                            {"threat_coverage_scope", "combat_start_basic_attacks_only"},
                            {"distance_metric", "manhattan"},
                            {"player_threat_coverage", player_threat_coverage},
                            {"opponent_threat_coverage", opponent_threat_coverage}
                        }},
                        {"player_decision_sequence", player_decision_sequences[a]},
                        {"strategic_context_sequence", snapshot.sequence},
                        {"opponent_decision_sequence", player_decision_sequences[b]},
                        {"opponent_strategic_context_sequence", strategic_context_sequences[b]},
                        {"player_hp_before", snapshot.player_hp},
                        {"opponent_hp_before", snapshot.opponent_hp},
                        {"player_unit_uuids", snapshot.player_unit_ids},
                        {"opponent_unit_uuids", snapshot.opponent_unit_ids},
                        {"player_roster_complete", snapshot.player_roster_complete},
                        {"opponent_roster_complete", snapshot.opponent_roster_complete},
                        {"player_units", serialize_team(input.player_a)},
                        {"opponent_units", serialize_team(input.player_b)},
                        {"simulator", {
                            {"name", "CombatEngine"},
                            {"version", "combat-engine-generic.v1"},
                            {"context", static_cast<int>(input.context)},
                            {"board_rows", input.config.board_rows},
                            {"board_cols", input.config.board_cols},
                            {"seed", input.seed},
                            {"config_seed", input.config.seed},
                            {"deterministic", input.config.deterministic},
                            {"debug", input.config.debug},
                            {"max_duration", input.config.max_duration},
                            {"max_events", input.config.max_events},
                            {"record_events", input.config.record_events},
                            {"record_damage", input.config.record_damage},
                            {"record_targets", input.config.record_targets},
                            {"record_positions", input.config.record_positions},
                            {"record_mana", input.config.record_mana},
                            {"record_abilities", input.config.record_abilities}
                        }},
                        {"snapshot_value_source", "authoritative_combat_engine_input_projection"},
                        {"mechanics_coverage_status", coverage_result.status},
                        {"mechanics_coverage_complete", coverage_result.complete},
                        {"fully_supported_unit_fraction", coverage_result.supported_fraction},
                        {"mechanics_coverage", {
                            {"units_seen", coverage.units_seen},
                            {"units_supported", coverage.units_supported},
                            {"unsupported_abilities", coverage.unsupported_abilities},
                            {"unsupported_traits", coverage.unsupported_traits},
                            {"unsupported_items", coverage.unsupported_items},
                            {"missing_scripts", coverage.missing_scripts},
                            {"unsupported_effects", coverage.unsupported_effects},
                            {"missing_ability_metadata", coverage.missing_ability_metadata},
                            {"missing_item_effect_metadata", coverage.missing_item_effect_metadata},
                            {"missing_trait_effect_metadata", coverage.missing_trait_effect_metadata},
                            {"missing_unit_provenance", coverage.missing_unit_provenance},
                            {"abilities_seen", coverage.abilities_seen},
                            {"abilities_supported", coverage.abilities_supported},
                            {"items_seen", coverage.items_seen},
                            {"items_supported", coverage.items_supported},
                            {"traits_seen", coverage.traits_seen},
                            {"traits_supported", coverage.traits_supported},
                            {"effects_seen", coverage.effects_seen},
                            {"effects_supported", coverage.effects_supported},
                            {"all_effects_catalogued", coverage.all_effects_catalogued}
                        }},
                        {"projection_snapshot_valid", projection_snapshot.valid},
                        {"projection_snapshot_validation_reason", projection_snapshot.validation_reason},
                        {"projection_status", "not_published_actual_matchup_resolved_after_decision_cycle"},
                        {"decision_eligible", false},
                        {"validated", snapshot_valid},
                        {"validation_reason", validation_reason}
                    };
                    events.emplace_back(
                        "COMBAT_SNAPSHOT_V2:" + combat_snapshot_event.dump());
                    auto reverse_combat_snapshot_event = combat_snapshot_event;
                    std::swap(reverse_combat_snapshot_event["player_id"],
                              reverse_combat_snapshot_event["opponent_id"]);
                    std::swap(reverse_combat_snapshot_event["player_units"],
                              reverse_combat_snapshot_event["opponent_units"]);
                    std::swap(reverse_combat_snapshot_event["player_unit_uuids"],
                              reverse_combat_snapshot_event["opponent_unit_uuids"]);
                    std::swap(reverse_combat_snapshot_event["player_roster_complete"],
                              reverse_combat_snapshot_event["opponent_roster_complete"]);
                    std::swap(reverse_combat_snapshot_event["player_decision_sequence"],
                              reverse_combat_snapshot_event["opponent_decision_sequence"]);
                    std::swap(reverse_combat_snapshot_event["strategic_context_sequence"],
                              reverse_combat_snapshot_event["opponent_strategic_context_sequence"]);
                    std::swap(reverse_combat_snapshot_event["player_hp_before"],
                              reverse_combat_snapshot_event["opponent_hp_before"]);
                    auto& reverse_matchup = reverse_combat_snapshot_event["matchup"];
                    std::swap(reverse_matchup["player_id"], reverse_matchup["opponent_id"]);
                    std::swap(reverse_matchup["player_side"], reverse_matchup["opponent_side"]);
                    std::swap(reverse_matchup["player_transform_id"], reverse_matchup["opponent_transform_id"]);
                    std::swap(reverse_matchup["player_threat_coverage"],
                              reverse_matchup["opponent_threat_coverage"]);
                    events.emplace_back(
                        "COMBAT_SNAPSHOT_V2:" + reverse_combat_snapshot_event.dump());
                    }
                }
                const auto combat = combat_engine.simulate(input);
                if (!combat.success || !combat.completed)
                    throw std::runtime_error("CombatEngine falhou no confronto " +
                        std::to_string(a) + " vs " + std::to_string(b) +
                        ": " + combat.error_code + " - " + combat.error_message);

                struct CombatUnitOwner {
                    std::int32_t player_id{-1};
                    std::string unit_uuid;
                    std::int32_t champion_id{-1};
                };
                std::unordered_map<std::int32_t, CombatUnitOwner> combat_unit_owners;
                std::array<bool, kPlayersPerLobby> board_unit_attribution_complete{};
                board_unit_attribution_complete.fill(true);
                const auto index_team_units = [&](const CombatTeam& team) {
                    if (team.player_id < 0 ||
                        team.player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) {
                        return;
                    }
                    const auto player_id = static_cast<std::size_t>(team.player_id);
                    for (const auto& unit : team.units) {
                        const auto slot = unit.source_board_position;
                        if (slot < 0 || slot >= static_cast<std::int32_t>(kBoardSlots)) continue;
                        const auto& instance =
                            player_envs[player_id].board[static_cast<std::size_t>(slot)];
                        if (!instance || instance->uuid.empty()) {
                            board_unit_attribution_complete[player_id] = false;
                            continue;
                        }
                        combat_unit_owners.emplace(unit.id, CombatUnitOwner{
                            team.player_id, instance->uuid, instance->champion_internal_id});
                    }
                };
                index_team_units(input.player_a);
                index_team_units(input.player_b);

                ++combat_sequence;
                if (combat_replay_enabled) {
                    current_simulation_artifact_id =
                        "native-sim-v1:" + std::to_string(episode_id) + ":" +
                        std::to_string(round + 1) + ":" +
                        std::to_string(combat_sequence) + ":" +
                        std::to_string(a) + ":" + std::to_string(b);
                }

                if (combat_replay_enabled) {
                // Persist the exact native simulator input and its result as a
                // deterministic diagnostic artifact. This is intentionally
                // separate from the authoritative replay artifact contract.
                const auto serialize_effect = [](const CombatEffectDefinition& effect) {
                    return nlohmann::json{
                        {"trigger", effect.trigger}, {"operation", effect.operation},
                        {"stat", effect.stat}, {"target", effect.target},
                        {"condition", effect.condition},
                        {"condition_trait", effect.condition_trait},
                        {"stack_key", effect.stack_key},
                        {"damage_type", static_cast<int>(effect.damage_type)},
                        {"value", effect.value}, {"duration", effect.duration},
                        {"interval", effect.interval}, {"delay", effect.delay},
                        {"health_threshold", effect.health_threshold},
                        {"max_stacks", effect.max_stacks},
                        {"min_trait_count", effect.min_trait_count},
                        {"percent_of_max_health", effect.percent_of_max_health},
                        {"percent_of_stat", effect.percent_of_stat},
                        {"scale_by_active_trait_count", effect.scale_by_active_trait_count},
                        {"scale_by_base_stat", effect.scale_by_base_stat}
                    };
                };
                const auto serialize_unit = [&](const CombatUnit& unit) {
                    nlohmann::json item_rows = nlohmann::json::array();
                    for (const auto& item : unit.items) {
                        nlohmann::json effects = nlohmann::json::array();
                        for (const auto& effect : item.effects) effects.push_back(serialize_effect(effect));
                        item_rows.push_back({
                            {"id", item.id}, {"api_name", item.api_name}, {"name", item.name},
                            {"attack_damage", item.attack_damage}, {"ability_power", item.ability_power},
                            {"attack_speed", item.attack_speed},
                            {"critical_strike_chance", item.critical_strike_chance},
                            {"critical_strike_damage", item.critical_strike_damage},
                            {"health", item.health}, {"armor", item.armor},
                            {"magic_resist", item.magic_resist}, {"mana", item.mana},
                            {"omnivamp", item.omnivamp},
                            {"damage_amplification", item.damage_amplification},
                            {"damage_reduction", item.damage_reduction},
                            {"grants_trait", item.grants_trait},
                            {"granted_trait_active_count", item.granted_trait_active_count},
                            {"is_temporary", item.is_temporary},
                            {"effects_complete", item.effects_complete}, {"effects", effects}
                        });
                    }
                    nlohmann::json trait_rows = nlohmann::json::array();
                    for (const auto& trait : unit.traits) {
                        nlohmann::json effects = nlohmann::json::array();
                        for (const auto& effect : trait.effects) effects.push_back(serialize_effect(effect));
                        trait_rows.push_back({
                            {"id", trait.id}, {"api_name", trait.api_name}, {"name", trait.name},
                            {"active_count", trait.active_count}, {"tier", trait.tier},
                            {"active", trait.active}, {"effects_complete", trait.effects_complete},
                            {"effects", effects}
                        });
                    }
                    const auto& ability = unit.ability;
                    return nlohmann::json{
                        {"id", unit.id}, {"api_name", unit.api_name}, {"name", unit.name},
                        {"star", unit.star}, {"team", static_cast<int>(unit.team)},
                        {"role", static_cast<int>(unit.role)},
                        {"position", {{"x", unit.position.x}, {"y", unit.position.y}}},
                        {"hp", unit.hp}, {"max_hp", unit.max_hp},
                        {"mana", unit.mana}, {"max_mana", unit.max_mana},
                        {"attack_damage", unit.attack_damage}, {"ability_power", unit.ability_power},
                        {"attack_speed", unit.attack_speed}, {"attack_range", unit.attack_range},
                        {"critical_strike_chance", unit.critical_strike_chance},
                        {"critical_strike_damage", unit.critical_strike_damage},
                        {"armor", unit.armor}, {"magic_resist", unit.magic_resist},
                        {"damage_amplification", unit.damage_amplification},
                        {"damage_reduction", unit.damage_reduction}, {"omnivamp", unit.omnivamp},
                        {"ability", {
                            {"id", ability.id}, {"api_name", ability.api_name},
                            {"name", ability.name}, {"description", ability.description},
                            {"metadata_complete", ability.metadata_complete},
                            {"mana_cost", ability.mana_cost}, {"initial_mana", ability.initial_mana},
                            {"target_type", static_cast<int>(ability.target_type)},
                            {"damage_type", static_cast<int>(ability.damage_type)},
                            {"base_damage", ability.base_damage},
                            {"base_healing", ability.base_healing},
                            {"shield_amount", ability.shield_amount},
                            {"ability_power_ratio", ability.ability_power_ratio},
                            {"attack_damage_ratio", ability.attack_damage_ratio},
                            {"area_radius", ability.area_radius}, {"duration", ability.duration},
                            {"has_damage", ability.has_damage}, {"has_healing", ability.has_healing},
                            {"has_shield", ability.has_shield}, {"has_buff", ability.has_buff},
                            {"has_debuff", ability.has_debuff},
                            {"has_area_effect", ability.has_area_effect},
                            {"variables", [&] {
                                nlohmann::json variables = nlohmann::json::array();
                                for (const auto& variable : ability.variables) {
                                    variables.push_back({
                                        {"name", variable.name}, {"values", variable.values}
                                    });
                                }
                                return variables;
                            }()}
                        }},
                        {"items", item_rows}, {"traits", trait_rows},
                        {"alive", unit.alive}, {"can_move", unit.can_move},
                        {"can_attack", unit.can_attack}, {"can_cast", unit.can_cast},
                        {"source_board_position", unit.source_board_position},
                        {"source_unit_uuid", unit.source_unit_uuid}
                    };
                };
                nlohmann::json player_a_units = nlohmann::json::array();
                nlohmann::json player_b_units = nlohmann::json::array();
                for (const auto& unit : input.player_a.units)
                    player_a_units.push_back(serialize_unit(unit));
                for (const auto& unit : input.player_b.units)
                    player_b_units.push_back(serialize_unit(unit));
                nlohmann::json result_units = nlohmann::json::array();
                for (const auto& unit : combat.units) {
                    result_units.push_back({
                        {"unit_id", unit.unit_id}, {"team", static_cast<int>(unit.team)},
                        {"survived", unit.survived}, {"initial_hp", unit.initial_hp},
                        {"final_hp", unit.final_hp}, {"damage_dealt", unit.damage_dealt},
                        {"damage_taken", unit.damage_taken}, {"healing_done", unit.healing_done},
                        {"kills", unit.kills}, {"attacks", unit.attacks},
                        {"ability_casts", unit.ability_casts},
                        {"final_x", unit.final_x}, {"final_y", unit.final_y}
                    });
                }
                const nlohmann::json simulation_artifact{
                    {"schema_version", 1},
                    {"artifact_id", current_simulation_artifact_id},
                    {"dataset_version", kSimulationDatasetVersion},
                    {"source", "native_combat_engine_simulation"},
                    {"authoritative_game_replay", false},
                    {"calibration_eligible", false},
                    {"match_id", episode_id}, {"round", round + 1},
                    {"combat_sequence", combat_sequence},
                    {"player_a_id", a}, {"player_b_id", b},
                    {"seed", input.seed},
                    {"context", static_cast<int>(input.context)},
                    {"simulator_version", "combat-engine-generic.v1"},
                    {"player_a_team", static_cast<int>(input.player_a.team)},
                    {"player_a_id", input.player_a.player_id},
                    {"player_a_hp", input.player_a.player_hp},
                    {"player_b_team", static_cast<int>(input.player_b.team)},
                    {"player_b_id", input.player_b.player_id},
                    {"player_b_hp", input.player_b.player_hp},
                    {"config", {
                        {"board_rows", input.config.board_rows},
                        {"board_cols", input.config.board_cols},
                        {"max_duration", input.config.max_duration},
                        {"max_events", input.config.max_events},
                        {"seed", input.config.seed},
                        {"deterministic", input.config.deterministic},
                        {"debug", input.config.debug},
                        {"record_events", input.config.record_events},
                        {"record_damage", input.config.record_damage},
                        {"record_targets", input.config.record_targets},
                        {"record_positions", input.config.record_positions},
                        {"record_mana", input.config.record_mana},
                        {"record_abilities", input.config.record_abilities}
                    }},
                    {"global_modifiers", [&] {
                        nlohmann::json modifiers = nlohmann::json::array();
                        for (const auto& modifier : input.global_modifiers) {
                            modifiers.push_back({
                                {"id", modifier.id}, {"source", modifier.source},
                                {"attack_damage", modifier.attack_damage},
                                {"ability_power", modifier.ability_power},
                                {"attack_speed", modifier.attack_speed},
                                {"health", modifier.health}, {"armor", modifier.armor},
                                {"magic_resist", modifier.magic_resist},
                                {"damage_amplification", modifier.damage_amplification},
                                {"damage_reduction", modifier.damage_reduction},
                                {"duration", modifier.duration}, {"temporary", modifier.temporary}
                            });
                        }
                        return modifiers;
                    }()},
                    {"player_a_units", player_a_units}, {"player_b_units", player_b_units},
                    {"result", {
                        {"success", combat.success}, {"completed", combat.completed},
                        {"timeout", combat.timeout}, {"winner", static_cast<int>(combat.winner)},
                        {"duration", combat.duration},
                        {"player_a_damage", combat.player_a_damage},
                        {"player_b_damage", combat.player_b_damage},
                        {"player_a_survivors", combat.player_a_survivors},
                        {"player_b_survivors", combat.player_b_survivors},
                        {"units", result_units}
                    }}
                };
                events.emplace_back(
                    "COMBAT_SIMULATION_REPLAY_V1:" + simulation_artifact.dump());
                }

                // Convert completed combat results into a factual per-unit
                // damage-share signal. Identity is joined through the persistent
                // board UUID; incomplete attribution never becomes evidence.
                if (combat.completed && !combat.timeout) {
                    std::array<double, kPlayersPerLobby> team_damage{};
                    std::array<std::unordered_map<std::int32_t, double>,
                        kPlayersPerLobby> champion_damage;
                    for (const auto& unit_result : combat.units) {
                        const auto owner = combat_unit_owners.find(unit_result.unit_id);
                        if (owner == combat_unit_owners.end() ||
                            owner->second.player_id < 0 ||
                            owner->second.player_id >= static_cast<std::int32_t>(kPlayersPerLobby) ||
                            owner->second.champion_id < 0) continue;
                        const auto player_index = static_cast<std::size_t>(owner->second.player_id);
                        const double dealt = std::max(0.0,
                            static_cast<double>(unit_result.damage_dealt));
                        if (!std::isfinite(dealt)) {
                            board_unit_attribution_complete[player_index] = false;
                            continue;
                        }
                        team_damage[player_index] += dealt;
                        champion_damage[player_index][owner->second.champion_id] += dealt;
                    }
                    for (const auto player_id : {a, b}) {
                        const auto player_index = static_cast<std::size_t>(player_id);
                        auto& published = strategic_board_contribution_evidence[player_index];
                        published.clear();
                        if (!board_unit_attribution_complete[player_index] ||
                            !std::isfinite(team_damage[player_index]) ||
                            team_damage[player_index] <= 0.0) continue;
                        for (const auto& [champion_id, damage] : champion_damage[player_index]) {
                            if (!std::isfinite(damage) || damage < 0.0) continue;
                            UnitBoardContributionEvidence evidence;
                            evidence.match_id = episode_id;
                            evidence.round = round;
                            evidence.combat_sequence = combat_sequence;
                            evidence.unit_damage = damage;
                            evidence.team_damage = team_damage[player_index];
                            evidence.damage_share = std::clamp(
                                damage / team_damage[player_index], 0.0, 1.0);
                            evidence.available = true;
                            published.emplace(champion_id, evidence);
                        }
                    }
                }
                if (combat_replay_enabled) {
                constexpr std::size_t kCombatDamageAuditLimit = 4096;
                for (const auto& damage_event : combat.damage_events) {
                    if (last_combat_damage_events.size() >= kCombatDamageAuditLimit) {
                        combat_damage_events_truncated = true;
        temporal_history_truncated = true;
                        break;
                    }
                    AuditCombatDamageEvent audit_event{};
                    audit_event.combat_sequence = combat_sequence;
                    audit_event.timestamp = damage_event.timestamp;
                    audit_event.source_unit_id = damage_event.source_unit_id;
                    audit_event.target_unit_id = damage_event.target_unit_id;
                    audit_event.damage_type =
                        static_cast<std::uint8_t>(damage_event.damage_type);
                    audit_event.raw_damage = damage_event.raw_damage;
                    audit_event.final_damage = damage_event.final_damage;
                    audit_event.critical = damage_event.critical;
                    audit_event.ability_damage = damage_event.ability_damage;

                    const auto source_owner =
                        combat_unit_owners.find(damage_event.source_unit_id);
                    if (source_owner != combat_unit_owners.end()) {
                        audit_event.source_player_id = source_owner->second.player_id;
                        audit_event.source_unit_uuid = source_owner->second.unit_uuid;
                    }
                    const auto target_owner =
                        combat_unit_owners.find(damage_event.target_unit_id);
                    if (target_owner != combat_unit_owners.end()) {
                        audit_event.target_player_id = target_owner->second.player_id;
                        audit_event.target_unit_uuid = target_owner->second.unit_uuid;
                    }
                    last_combat_damage_events.push_back(std::move(audit_event));
                }

                constexpr std::size_t kCombatTypedEventAuditLimit = 4096;
                for (const auto& attack_event : combat.attack_events) {
                    if (last_combat_attack_events.size() >= kCombatTypedEventAuditLimit) {
                        combat_attack_events_truncated = true;
        temporal_history_truncated = true;
                        break;
                    }
                    AuditCombatAttackEvent audit_event{};
                    audit_event.combat_sequence = combat_sequence;
                    audit_event.timestamp = attack_event.timestamp;
                    audit_event.source_unit_id = attack_event.source_unit_id;
                    audit_event.target_unit_id = attack_event.target_unit_id;
                    audit_event.critical = attack_event.critical;
                    audit_event.damage = attack_event.damage;
                    const auto source_owner = combat_unit_owners.find(attack_event.source_unit_id);
                    if (source_owner != combat_unit_owners.end()) {
                        audit_event.source_player_id = source_owner->second.player_id;
                        audit_event.source_unit_uuid = source_owner->second.unit_uuid;
                    }
                    const auto target_owner = combat_unit_owners.find(attack_event.target_unit_id);
                    if (target_owner != combat_unit_owners.end()) {
                        audit_event.target_player_id = target_owner->second.player_id;
                        audit_event.target_unit_uuid = target_owner->second.unit_uuid;
                    }
                    last_combat_attack_events.push_back(std::move(audit_event));
                }

                for (const auto& death_event : combat.death_events) {
                    if (last_combat_death_events.size() >= kCombatTypedEventAuditLimit) {
                        combat_death_events_truncated = true;
        temporal_history_truncated = true;
                        break;
                    }
                    AuditCombatDeathEvent audit_event{};
                    audit_event.combat_sequence = combat_sequence;
                    audit_event.timestamp = death_event.timestamp;
                    audit_event.unit_id = death_event.unit_id;
                    audit_event.killer_unit_id = death_event.killer_unit_id;
                    const auto unit_owner = combat_unit_owners.find(death_event.unit_id);
                    if (unit_owner != combat_unit_owners.end()) {
                        audit_event.unit_player_id = unit_owner->second.player_id;
                        audit_event.unit_uuid = unit_owner->second.unit_uuid;
                    }
                    const auto killer_owner = combat_unit_owners.find(death_event.killer_unit_id);
                    if (killer_owner != combat_unit_owners.end()) {
                        audit_event.killer_player_id = killer_owner->second.player_id;
                        audit_event.killer_unit_uuid = killer_owner->second.unit_uuid;
                    }
                    last_combat_death_events.push_back(std::move(audit_event));
                }
                }

                events.emplace_back("COMBAT: jogador " + std::to_string(a) +
                    " vs " + std::to_string(b) + ", eventos=" +
                    std::to_string(combat.events_processed));
                if (combat.timeout) {
                    events.emplace_back(
                        "COMBAT_TIMEOUT: resultado parcial aceito para " +
                        std::to_string(a) + " vs " + std::to_string(b));
                }
                if (combat.winner == CombatWinner::PLAYER_A) {
                    winner = a; loser = b;
                    winner_survivors = combat.player_a_survivors;
                    loser_survivors = combat.player_b_survivors;
                } else if (combat.winner == CombatWinner::PLAYER_B) {
                    winner = b; loser = a;
                    winner_survivors = combat.player_b_survivors;
                    loser_survivors = combat.player_a_survivors;
                } else {
                    // Um empate do simulador (por exemplo, timeout simultâneo)
                    // não pode bloquear a lobby indefinidamente. Sem vencedor
                    // e sem bônus de streak, ambos recebem o dano de rodada
                    // acrescido dos sobreviventes adversários.
                    const auto damage_to_a = stage_damage(stage) +
                        std::max(0, combat.player_b_survivors);
                    const auto damage_to_b = stage_damage(stage) +
                        std::max(0, combat.player_a_survivors);
                    const double hp_a_before = player_envs[a].info.hp;
                    const double hp_b_before = player_envs[b].info.hp;
                    apply_damage(a, damage_to_a);
                    apply_damage(b, damage_to_b);
                    publish_combat_outcome(a, b, damage_to_a, hp_a_before,
                        player_envs[a].info.hp, "draw", "combat-engine-generic.v1",
                        combat_coverage_status);
                    publish_combat_outcome(b, a, damage_to_b, hp_b_before,
                        player_envs[b].info.hp, "draw", "combat-engine-generic.v1",
                        combat_coverage_status);
                    sync_player_economy(a);
                    sync_player_economy(b);
                    events.emplace_back("COMBAT_DRAW_DAMAGE: jogadores " +
                        std::to_string(a) + " e " + std::to_string(b) +
                        ", dano=" + std::to_string(damage_to_a) +
                        "/" + std::to_string(damage_to_b));
                    continue;
                }
            }

            ++player_envs[winner].info.wins;
            ++player_envs[loser].info.losses;
            const auto gold_before_credit = player_envs[winner].economy.gold;
            const auto win_streak_before = player_envs[winner].economy.win_streak;
            economy_engine.register_pvp_win(player_envs[winner].economy);
            const auto gold_after_credit = player_envs[winner].economy.gold;
            AuditPvpResultCreditEvent pvp_credit_event{};
            pvp_credit_event.combat_sequence = combat_sequence;
            pvp_credit_event.winner_player_id = static_cast<std::int32_t>(winner);
            pvp_credit_event.loser_player_id = static_cast<std::int32_t>(loser);
            pvp_credit_event.gold_before_credit = gold_before_credit;
            pvp_credit_event.gold_after_credit = gold_after_credit;
            pvp_credit_event.credited_gold = gold_after_credit - gold_before_credit;
            pvp_credit_event.win_streak_before = win_streak_before;
            pvp_credit_event.win_streak_after = player_envs[winner].economy.win_streak;
            last_pvp_result_credit_events.push_back(std::move(pvp_credit_event));
            economy_engine.register_loss(player_envs[loser].economy);
            const auto damage = stage_damage(stage) + std::max(0, winner_survivors);
            const double loser_hp_before = player_envs[loser].info.hp;
            apply_damage(loser, damage);
            publish_combat_outcome(loser, winner, damage, loser_hp_before,
                player_envs[loser].info.hp, "resolved", 
                combat_coverage_status == "not_applicable_empty_board"
                    ? "not_applicable_empty_board" : "combat-engine-generic.v1",
                combat_coverage_status);
            const double winner_hp_before = player_envs[winner].info.hp;
            publish_combat_outcome(winner, loser, 0, winner_hp_before,
                player_envs[winner].info.hp,
                combat_coverage_status == "not_applicable_empty_board"
                    ? "empty_board_auto_win" : "resolved_win",
                combat_coverage_status == "not_applicable_empty_board"
                    ? "not_applicable_empty_board" : "combat-engine-generic.v1",
                combat_coverage_status);
            const double winner_reward = combat_reward(
                true, damage, 0, loser_survivors, winner_survivors);
            const double loser_reward = combat_reward(
                false, 0, damage, winner_survivors, loser_survivors);
            player_envs[winner].last_combat_reward = winner_reward;
            player_envs[loser].last_combat_reward = loser_reward;
            combat_rewards[winner] += static_cast<float>(winner_reward);
            combat_rewards[loser] += static_cast<float>(loser_reward);
            rewards[winner] += static_cast<float>(winner_reward);
            rewards[loser] += static_cast<float>(loser_reward);
            events.emplace_back("COMBAT_WIN: jogador " + std::to_string(winner) +
                ", dano=" + std::to_string(damage) +
                ", sobreviventes=" + std::to_string(winner_survivors));
            sync_player_economy(winner);
            sync_player_economy(loser);
        }

        eliminate_players(events);
        finish_if_one_player_left();
    }
};

TFTEngine::Impl::PlayerTransition TFTEngine::Impl::PlayerEnv::step(
    TFTEngine::Impl& lobby,
    std::size_t player_id,
    const PlayerAction& player_action
) {

        const auto& action = player_action.values;

        const auto type = action[0];
        if (!movement_sequence_round_initialized ||
            movement_sequence_round != lobby.round) {
            movement_sequence_round = lobby.round;
            movement_sequence_round_initialized = true;
            movement_sequence_length = 0;
        }
        last_item_action = {};

        const auto shop_slot = action[1];
        actions_taken_this_round = std::min<std::uint32_t>(
            kActionMemoryHorizon, actions_taken_this_round + 1);
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            if (board[slot]) {
                board_move_age[slot] = std::min<std::uint32_t>(
                    kActionMemoryHorizon, board_move_age[slot] + 1);
            } else {
                board_move_age[slot] = kActionMemoryHorizon;
            }
        }

        auto& economy = this->economy;
        auto& shop = *this->shop;
        const auto old_gold = economy.gold;
        const auto old_level = economy.level;
        const auto old_xp = economy.xp;
        int old_board_count = 0;
        std::array<std::string, kBoardSlots> old_board_layout{};
        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>> old_owned_by_star;
        const auto count_old_owned = [&old_owned_by_star](const auto& unit) {
            if (!unit) return;
            const auto star = static_cast<std::size_t>(std::clamp(unit->star, 1, 3));
            ++old_owned_by_star[unit->champion_internal_id][star];
        };
        for (const auto& unit : this->board) count_old_owned(unit);
        for (const auto& unit : this->bench) count_old_owned(unit);
        std::int32_t progression_champion_id = -1;
        std::int32_t progression_sold_star = 0;
        bool progression_sale_restricted = false;
        const bool progression_bench_full_before = std::all_of(
            this->bench.begin(), this->bench.end(),
            [](const auto& unit) { return unit.has_value(); });
        bool progression_bench_capacity_relieved = false;
        double progression_sale_context_multiplier = 1.0;
        bool bought_unit_successfully = false;
        bool bought_upgrade = false;
        bool purchase_rolled_back = false;
        std::int32_t purchase_attempted_cost = 0;
        std::int32_t purchase_refund = 0;
        std::vector<std::string> affected_unit_uuids;
        double item_assignment_reward = 0.0;
        bool board_capacity_violation = false;
        bool anti_loop_blocked = false;
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            if (this->board[slot]) {
                ++old_board_count;
                old_board_layout[slot] = this->board[slot]->uuid;
            }
        }

        if (!this->info.alive) {
            lobby.refresh_masks(player_id);
            PlayerTransition transition{};
            transition.status_reason = "player_eliminated";
            return transition;
        }

        // Compare only legal BUY candidates from this exact pre-action shop.
        // The candidate value is derived from physical owned copies and the
        // native 3-copy upgrade recipe; no Evaluator/planner score is read.
        bool opportunity_selected_candidate_available = false;
        std::int32_t opportunity_selected_champion_id = -1;
        std::int32_t opportunity_selected_shop_slot = -1;
        std::int32_t opportunity_forgone_champion_id = -1;
        std::int32_t opportunity_forgone_shop_slot = -1;
        std::int32_t opportunity_alternatives_considered = 0;
        double opportunity_selected_value = 0.0;
        double opportunity_forgone_value = 0.0;
        if (type == 0 && action_masks.type_mask[0] == 1) {
            const auto marginal_copy_value = [&](std::int32_t champion_id) {
                std::array<std::int32_t, 4> owned_by_star{};
                const auto count_owned = [&](const auto& unit) {
                    if (!unit || unit->champion_internal_id != champion_id) return;
                    const auto star = static_cast<std::size_t>(
                        std::clamp(static_cast<std::int32_t>(unit->star), 1, 3));
                    ++owned_by_star[star];
                };
                for (const auto& unit : board) count_owned(unit);
                for (const auto& unit : bench) count_owned(unit);
                std::int32_t highest_star = 0;
                for (std::int32_t star = 3; star >= 1; --star) {
                    if (owned_by_star[static_cast<std::size_t>(star)] > 0) {
                        highest_star = star;
                        break;
                    }
                }
                return strategy::marginal_one_star_copy_opportunity_value(
                    owned_by_star, highest_star);
            };
            for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                if (action_masks.shop_mask[slot] != 1) continue;
                const auto* offer = shop.get_unit(static_cast<std::int32_t>(slot));
                if (offer == nullptr || offer->star != 1) continue;
                const auto value = marginal_copy_value(offer->champion_internal_id);
                if (static_cast<std::int32_t>(slot) == shop_slot) {
                    opportunity_selected_candidate_available = true;
                    opportunity_selected_champion_id = offer->champion_internal_id;
                    opportunity_selected_shop_slot = static_cast<std::int32_t>(slot);
                    opportunity_selected_value = value;
                } else {
                    ++opportunity_alternatives_considered;
                    if (opportunity_forgone_shop_slot < 0 || value > opportunity_forgone_value) {
                        opportunity_forgone_champion_id = offer->champion_internal_id;
                        opportunity_forgone_shop_slot = static_cast<std::int32_t>(slot);
                        opportunity_forgone_value = value;
                    }
                }
            }
        }

        const double board_quality_before = lobby.board_quality_score(player_id);
        const std::uint32_t board_quality_stage = lobby.stage;
        const double economic_xp_progress_before =
            lobby.economic_xp_progress(economy);
        const std::int32_t economic_xp_to_next_before =
            lobby.economy_engine.get_xp_to_next(economy);
        const std::int32_t economic_interest_before =
            lobby.economy_engine.get_interest(old_gold);
        const double economic_hp_before =
            std::clamp(static_cast<double>(this->info.hp), 0.0, 100.0);
        const std::int32_t economic_win_streak_before = economy.win_streak;
        const std::int32_t economic_loss_streak_before = economy.loss_streak;
        const bool emergency_spend_pressure =
            economic_hp_before <= 35.0 || economic_loss_streak_before >= 3 ||
            (std::isfinite(board_quality_before) && board_quality_before <= -0.35);
        // PASS is charged only when chosen as the player's first action in a
        // round; later PASS actions are waiting turns, not repeated decisions.
        const double economic_shop_opportunity_before =
            (type == 1 || type == 2)
                ? lobby.economic_shop_opportunity_score(player_id)
                : type == 6 && actions_taken_this_round == 1
                    ? lobby.economic_shop_opportunity_score(
                        player_id, emergency_spend_pressure ? 0 : 50)
                    : 0.0;
        const bool economic_bench_reserve_available = std::any_of(
            this->bench.begin(), this->bench.end(),
            [](const auto& unit) { return unit.has_value(); });
        const double economic_capacity_pressure = type == 2
            ? lobby.economic_capacity_pressure(player_id, old_board_count) : 0.0;
        // Stabilization urgency combines HP, weak native board quality and
        // loss-streak pressure. A win streak offsets urgency slightly; neither
        // streak is itself rewarded or treated as an action consequence.
        const double streak_pressure =
            0.02 * static_cast<double>(std::clamp(economic_loss_streak_before, 0, 5)) -
            0.01 * static_cast<double>(std::clamp(economic_win_streak_before, 0, 5));

        if (type == 0) {
            // BUY
            const auto* offer = shop.get_unit(shop_slot);

            std::size_t free_slot = kBenchSlots;

            for (std::size_t slot = 0;
                 slot < kBenchSlots;
                 ++slot) {
                if (!this->bench[slot]) {
                    free_slot = slot;
                    break;
                }
            }

            if (offer && free_slot < kBenchSlots) {
                // Progression attribution follows the actual selected shop
                // offer, independently of opportunity-cost evidence availability.
                progression_champion_id = offer->champion_internal_id;
                const auto* definition =
                    lobby.catalog->find_by_id(
                        offer->champion_internal_id
                    );

                if (definition &&
                    economy.gold >= definition->cost &&
                    lobby.economy_engine.spend_gold(
                        economy,
                        definition->cost
                    )) {
                    purchase_attempted_cost = definition->cost;
                    auto purchased =
                        shop.take_unit(shop_slot);

                    if (purchased) {
                        bought_unit_successfully = true;
                        this->bench[free_slot] = std::move(*purchased);

                        // Auto-upgrade 3x1★ -> 2★ e 3x2★ -> 3★.
                        // O pool não muda: as cópias continuam pertencendo ao jogador.
                        auto& bought_unit = this->bench[free_slot];
                        if (bought_unit) affected_unit_uuids.push_back(bought_unit->uuid);
                        while (bought_unit && bought_unit->star < 3) {
                            const auto champion_id = bought_unit->champion_internal_id;
                            const auto star = bought_unit->star;
                            std::vector<std::pair<bool, std::size_t>> matches;
                            matches.emplace_back(false, free_slot);
                            for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
                                if (slot != free_slot && this->bench[slot] &&
                                    this->bench[slot]->champion_internal_id == champion_id &&
                                    this->bench[slot]->star == star)
                                    matches.emplace_back(false, slot);
                            }
                            for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
                                if (this->board[slot] &&
                                    this->board[slot]->champion_internal_id == champion_id &&
                                    this->board[slot]->star == star)
                                    matches.emplace_back(true, slot);
                            }
                            if (matches.size() < 3) break;
                            bought_upgrade = true;
                            std::size_t removed = 0;
                            for (const auto& [on_board, slot] : matches) {
                                if (!on_board && slot == free_slot) continue;
                                auto& consumed = on_board ? this->board[slot] : this->bench[slot];
                                if (consumed) affected_unit_uuids.push_back(consumed->uuid);
                                if (consumed && this->item_engine) {
                                    (void)this->item_engine->transfer_equipped_on_merge(
                                        consumed->uuid, bought_unit->uuid);
                                }
                                if (on_board) this->board[slot].reset();
                                else this->bench[slot].reset();
                                if (++removed == 2) break;
                            }
                            bought_unit->star = star + 1;
                            if (this->item_engine)
                                lobby.sync_unit_items_from_engine(player_id, bought_unit->uuid);
                        }
                        lobby.register_position_state(player_id);
                    } else {
                        const auto gold_after_refund = economy.gold;
                        lobby.economy_engine.add_gold(
                            economy,
                            definition->cost
                        );
                        purchase_refund = std::max<std::int32_t>(
                            0, economy.gold - gold_after_refund);
                        purchase_rolled_back =
                            purchase_refund == definition->cost &&
                            economy.gold == old_gold;
                    }
                }
            }
        } else if (type == 1) {
            if (economy.gold >= EconomyEngine::REROLL_COST &&
                lobby.economy_engine.spend_gold(economy, EconomyEngine::REROLL_COST)) {
                shop.reroll(economy.level);
            }
        } else if (type == 2) {
            // BUY XP
            (void)lobby.economy_engine.buy_xp(economy);
        } else if (type == 3) {
            // MOVE_BENCH: implantação ou substituição de uma unidade.
            auto& anti_loop = this->anti_loop;
            anti_loop.record_execution_attempt();

            const auto source = action[2];
            const auto target = action[3];
            const auto source_index = static_cast<std::size_t>(source);
            const auto target_index = static_cast<std::size_t>(target);
            const bool reusable_preflight =
                move_preflight.valid &&
                move_preflight.mask_generation == mask_generation &&
                move_preflight.action == action;
            const bool capacity_violation =
                !this->board[target_index].has_value() &&
                old_board_count >= economy.level;
            if (capacity_violation ||
                (reusable_preflight && move_preflight.capacity_violation)) {
                board_capacity_violation = true;
                move_preflight.valid = false;
            } else {
                std::string block_reason;
                bool move_allowed = false;
                if (reusable_preflight) {
                    move_allowed = move_preflight.allowed;
                    block_reason = move_preflight.block_reason;
                } else {
                    const auto state = lobby.build_decision_state(player_id);
                    move_allowed = lobby.action_mask_engine.is_bench_to_board_move_allowed(
                        state, anti_loop, source, target, &block_reason);
                }
                move_preflight.valid = false;
                if (block_reason == "invalid") {
                    throw std::invalid_argument("Movimento bench->board invalido apos preflight.");
                }

                const auto to_identity = [](const UnitInstance& instance) {
                    decision::UnitIdentity identity;
                    identity.uuid = instance.uuid;
                    identity.id = instance.champion_internal_id;
                    identity.textual_id = instance.champion_id;
                    identity.star = static_cast<std::uint8_t>(
                        std::clamp(instance.star, 1, 3));
                    return identity;
                };
                const auto unit_identity =
                    std::optional<decision::UnitIdentity>{to_identity(*this->bench[source_index])};
                const auto displaced_unit_identity = this->board[target_index]
                    ? std::optional<decision::UnitIdentity>{to_identity(*this->board[target_index])}
                    : std::nullopt;
                const std::string move_type = "bench_to_board";
                if (!move_allowed) {
                    anti_loop_blocked = true;
                    (void)anti_loop.block_move(move_type, source, target, unit_identity);
                    anti_loop.record_execution_block(
                        block_reason.empty() ? "cycle" : block_reason
                    );
                } else {
                    const std::string moved_uuid = this->bench[source_index]->uuid;
                    if (!moved_uuid.empty()) affected_unit_uuids.push_back(moved_uuid);
                    if (this->board[target_index]) affected_unit_uuids.push_back(this->board[target_index]->uuid);
                    (void)anti_loop.register_move(
                        move_type, source, target, unit_identity, displaced_unit_identity
                    );
                    if (this->board[target_index]) {
                        std::swap(this->board[target_index], this->bench[source_index]);
                    } else {
                        this->board[target_index] = std::move(this->bench[source_index]);
                        this->bench[source_index].reset();
                    }
                    anti_loop.record_successful_move(move_type);
                    board_move_age[target_index] = 0;
                    lobby.register_position_state(player_id);
                }
            }
        } else if (type == 4) {
            // MOVE_BOARD: movimento ou troca
            auto& anti_loop = this->anti_loop;

            anti_loop.record_execution_attempt();

            const auto source = action[4];
            const auto target = action[5];

            const auto source_index = static_cast<std::size_t>(source);
            const auto target_index = static_cast<std::size_t>(target);
            const bool reusable_preflight =
                move_preflight.valid &&
                move_preflight.mask_generation == mask_generation &&
                move_preflight.action == action;
            std::string block_reason;
            bool move_allowed = false;
            if (reusable_preflight) {
                move_allowed = move_preflight.allowed;
                block_reason = move_preflight.block_reason;
            } else {
                const auto state = lobby.build_decision_state(player_id);
                move_allowed = lobby.action_mask_engine.is_board_move_allowed(
                    state, anti_loop, source, target, &block_reason
                );
            }
            move_preflight.valid = false;
            if (block_reason == "invalid") {
                throw std::invalid_argument("Movimento board invalido apos preflight.");
            }

            decision::UnitIdentity source_identity;
            source_identity.uuid = this->board[source_index]->uuid;
            source_identity.id = this->board[source_index]->champion_internal_id;
            source_identity.textual_id = this->board[source_index]->champion_id;
            source_identity.star = static_cast<std::uint8_t>(
                std::clamp(this->board[source_index]->star, 1, 3));
            const auto unit_identity =
                std::optional<decision::UnitIdentity>{std::move(source_identity)};
            const std::string move_type = this->board[target_index]
                ? "board_swap" : "board_move";
            std::optional<decision::UnitIdentity> displaced_unit_identity;
            if (move_type == "board_swap" && this->board[target_index]) {
                decision::UnitIdentity displaced_identity;
                displaced_identity.uuid = this->board[target_index]->uuid;
                displaced_identity.id = this->board[target_index]->champion_internal_id;
                displaced_identity.textual_id = this->board[target_index]->champion_id;
                displaced_identity.star = static_cast<std::uint8_t>(
                    std::clamp(this->board[target_index]->star, 1, 3));
                displaced_unit_identity = std::move(displaced_identity);
            }
            if (!move_allowed) {
                anti_loop_blocked = true;
                (void)anti_loop.block_move(move_type, source, target, unit_identity);
                anti_loop.record_execution_block(
                    block_reason.empty() ? "cycle" : block_reason
                );
            } else {
                (void)anti_loop.register_move(
                    move_type, source, target, unit_identity, displaced_unit_identity);
                if (this->board[source_index]) affected_unit_uuids.push_back(this->board[source_index]->uuid);
                if (this->board[target_index]) affected_unit_uuids.push_back(this->board[target_index]->uuid);
                if (move_type == "board_swap") {
                    std::swap(this->board[source_index], this->board[target_index]);
                } else {
                    this->board[target_index] = std::move(this->board[source_index]);
                    this->board[source_index].reset();
                }
                anti_loop.record_successful_move(move_type);
                board_move_age[target_index] = 0;
                if (move_type == "board_swap") board_move_age[source_index] = 0;
                else board_move_age[source_index] = kActionMemoryHorizon;
                lobby.register_position_state(player_id);
            }
        } else if (type == 7 || type == 8) {
            if (!this->item_engine) throw std::invalid_argument("Catalogo de itens nao configurado.");
            if (type == 7 && this->item_engine->has_pending_anvil()) {
                // The option index is the only meaningful argument while an
                // anvil is pending; target-head index zero is a masked sentinel.
                const auto* pending = this->item_engine->pending_anvil();
                const auto option = static_cast<std::size_t>(action[1]);
                if (!pending || option >= pending->options.size())
                    throw std::invalid_argument("Opcao de bigorna fora das opcoes oferecidas.");
                last_item_action.kind = pending->kind == items::ItemAnvilKind::COMPONENT
                    ? "anvil_component_choice" : "anvil_completed_item_choice";
                last_item_action.item_id = pending->options[option];
                if (!this->item_engine->choose_anvil_option(option))
                    throw std::invalid_argument("Escolha de opcao da bigorna rejeitada.");
                // Anvil selection is a grant, not an equip or craft operation.
            } else {
                const auto target_index = static_cast<std::size_t>(type == 7 ? action[2] : action[3]);
                auto* target_unit = lobby.item_target_unit(player_id, target_index);
                if (!target_unit) throw std::invalid_argument("Alvo de item nao existe.");
                const auto profiles = lobby.semantic_item_unit_profiles(player_id);
                items::ItemActionCommand command;
                command.operation = type == 7 ? items::ItemOperation::EQUIP_FROM_INVENTORY
                                               : items::ItemOperation::CRAFT_AND_EQUIP;
                command.target_unit_uuid = target_unit->uuid;
                last_item_action.kind = type == 7 ? "equip_inventory_item" : "craft_and_equip";
                last_item_action.target_uuid = target_unit->uuid;
                last_item_action.target_slot = static_cast<std::int32_t>(target_index < kBoardSlots
                    ? target_index : target_index - kBoardSlots);
                last_item_action.target_on_board = target_index < kBoardSlots;
                if (type == 7) {
                    const auto slot = static_cast<std::size_t>(action[1]);
                    if (slot >= this->item_engine->inventory().size()) throw std::invalid_argument("Indice de item fora do inventario.");
                    command.item_id = this->item_engine->inventory()[slot];
                    last_item_action.item_id = command.item_id;
                } else {
                    const auto first = static_cast<std::size_t>(action[1]);
                    const auto second = static_cast<std::size_t>(action[2]);
                    if (!lobby.item_catalog || first >= lobby.item_catalog->components.size() ||
                        second >= lobby.item_catalog->components.size())
                        throw std::invalid_argument("Indice de tipo de componente fora do catalogo.");
                    command.first_component_id = lobby.item_catalog->components[first].first;
                    command.second_component_id = lobby.item_catalog->components[second].first;
                    last_item_action.first_component = command.first_component_id;
                    last_item_action.second_component = command.second_component_id;
                }
                const auto result = this->item_engine->apply_action(command, profiles);
                if (!result.success) throw std::invalid_argument("Acao de item rejeitada: " + result.reason);
                affected_unit_uuids.push_back(target_unit->uuid);

                // Score the actual catalog item and selected unit after the action
                // succeeds. Combat remains the source of truth for the long-term value.
                const auto& equipped_items = this->item_engine->equipped(target_unit->uuid);
                const auto target_profile = std::find_if(
                    profiles.begin(), profiles.end(),
                    [&](const items::UnitProfile& profile) { return profile.uuid == target_unit->uuid; });
                if (!equipped_items.empty() && target_profile != profiles.end()) {
                    const auto* item_definition = this->item_engine->find(equipped_items.back());
                    if (item_definition) {
                        double role_alignment = 0.0;
                        switch (target_profile->role) {
                            case 0: role_alignment = item_definition->tank_weight; break;
                            case 1: role_alignment = item_definition->carry_weight; break;
                            case 2: role_alignment = item_definition->support_weight; break;
                            case 3: role_alignment = std::max(
                                item_definition->carry_weight, item_definition->tank_weight); break;
                            case 4: role_alignment = item_definition->carry_weight; break;
                            default: role_alignment = item_definition->utility_weight; break;
                        }
                        const double numeric_strength = reward_model::item_immediate_strength(
                            item_definition->attack_damage,
                            item_definition->attack_speed,
                            item_definition->max_health,
                            item_definition->armor,
                            item_definition->critical_strike_chance,
                            item_definition->critical_strike_damage,
                            item_definition->omnivamp,
                            item_definition->damage_amplification,
                            item_definition->damage_reduction,
                            item_definition->ability_power,
                            item_definition->magic_resist,
                            item_definition->mana);
                        const double supported_effect_strength =
                            this->item_engine->item_effect_strength(
                                item_definition->id, *target_profile);
                        // Combine numeric stats and explicitly simulated passives
                        // without counting the same effect additively twice.
                        const double immediate_strength = 1.0 -
                            (1.0 - std::clamp(numeric_strength, 0.0, 1.0)) *
                            (1.0 - std::clamp(supported_effect_strength, 0.0, 1.0));
                        const auto item_assignment =
                            RewardManager::calculate_item_assignment_reward(
                                type, immediate_strength, target_profile->composition_fit,
                                role_alignment, static_cast<std::int32_t>(lobby.stage),
                                true, result.success);
                        item_assignment_reward = item_assignment.total;
                        last_item_action.item_id = item_definition->id;
                        last_item_action.fit = this->item_engine->item_fit(
                            item_definition->id, *target_profile);
                        last_item_action.immediate_strength = immediate_strength;
                        last_item_action.composition_fit = target_profile->composition_fit;
                        last_item_action.role_alignment = role_alignment;
                        last_item_action.assignment_reward = item_assignment_reward;
                        last_item_action.assignment_evidence_available = item_assignment.evidence_accepted;
                    }
                }
                lobby.sync_unit_items_from_engine(player_id, target_unit->uuid);
            }
        } else if (type == 5) {
            // SELL: vender unidade do banco
            const auto bench_slot =
                static_cast<std::size_t>(action[2]);

            if (bench_slot < kBenchSlots &&
                this->bench[bench_slot]) {
                const auto& unit =
                    *this->bench[bench_slot];
                progression_champion_id = unit.champion_internal_id;
                progression_sold_star = std::clamp(unit.star, 1, 3);
                progression_sale_restricted = !unit.items.empty() ||
                    (this->item_engine && !this->item_engine->equipped(unit.uuid).empty());

                const auto* definition =
                    lobby.catalog->find_by_id(
                        unit.champion_internal_id
                    );

                if (definition) {
                    const std::string sold_uuid = unit.uuid;
                    const auto sell_value = EconomyEngine::get_sell_value(
                        definition->cost, unit.star);
                    // Só confirma a venda se a devolução ao pool
                    // for aceita.
                    bool returned_all_copies = true;
                    const auto copies = star_copies(unit.star);
                    std::int32_t returned = 0;
                    for (; returned < copies; ++returned) {
                        if (!lobby.pool->give_back(unit.champion_internal_id)) {
                            returned_all_copies = false;
                            break;
                        }
                    }
                    if (returned_all_copies) {
                        affected_unit_uuids.push_back(sold_uuid);
                        // Equipment belongs to the player, not to the unit.
                        // Return it to the bag before removing the unit so it
                        // can be equipped on another unit without loss/duplication.
                        if (this->item_engine &&
                            !this->item_engine->return_equipped_to_inventory(sold_uuid)) {
                            for (std::int32_t copy = 0; copy < returned; ++copy)
                                (void)lobby.pool->take(unit.champion_internal_id);
                            returned_all_copies = false;
                        } else {
                            this->bench[bench_slot].reset();
                            (void)lobby.economy_engine.add_gold(economy, sell_value);
                            lobby.register_position_state(player_id);
                        }
                    } else {
                        for (std::int32_t copy = 0; copy < returned; ++copy)
                            (void)lobby.pool->take(unit.champion_internal_id);
                    }
                }
            }
        } else if (type == 6) {
            // PASS
        }

        lobby.sync_player_economy(player_id);
        // The action carrier is assembled after execution from independently
        // versioned native board-quality and contextual economy evidence.
        // Recommendation/Evaluator outputs remain excluded. Combat and terminal
        // placement are separate delayed components.
        double action_reward = 0.0;
        bool success = false;
        if (type == 0) {
            // A purchase is successful even when it immediately merges copies.
            success = bought_unit_successfully;
        } else if (type == 1) {
            success = economy.gold == old_gold - EconomyEngine::REROLL_COST;
        } else if (type == 2) {
            success = economy.gold == old_gold - EconomyEngine::BUY_XP_COST;
        } else if (type == 3 || type == 4) {
            bool board_layout_changed = false;
            for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
                const std::string current_uuid = this->board[slot]
                    ? this->board[slot]->uuid : std::string{};
                if (current_uuid != old_board_layout[slot]) {
                    board_layout_changed = true;
                    break;
                }
            }
            success = board_layout_changed && !board_capacity_violation &&
                !anti_loop_blocked;
        } else if (type == 5) {
            success = economy.gold > old_gold;
        } else {
            // PASS and validated item actions are successful handler outcomes;
            // their value is learned from subsequent combat/placement.
            success = true;
        }

        std::array<std::int32_t, 4> progression_copies_before{};
        std::array<std::int32_t, 4> progression_copies_after{};
        if (progression_champion_id >= 0) {
            const auto before = old_owned_by_star.find(progression_champion_id);
            if (before != old_owned_by_star.end())
                progression_copies_before = before->second;
            const auto count_after = [&](const auto& unit) {
                if (!unit || unit->champion_internal_id != progression_champion_id) return;
                const auto star = static_cast<std::size_t>(std::clamp(unit->star, 1, 3));
                ++progression_copies_after[star];
            };
            for (const auto& unit : this->board) count_after(unit);
            for (const auto& unit : this->bench) count_after(unit);
        }
        if (type == 5 && progression_champion_id >= 0) {
            const auto& runtime = lobby.composition_intelligence_players[player_id];
            if (runtime.planner_outputs_valid && !runtime.unit_priorities.stale) {
                const auto priority = std::find_if(
                    runtime.unit_priorities.units.begin(), runtime.unit_priorities.units.end(),
                    [&](const auto& unit) { return unit.champion_id == progression_champion_id; });
                if (priority != runtime.unit_priorities.units.end() &&
                    std::isfinite(priority->confidence) && priority->confidence >= 0.25) {
                    using composition_intelligence::UnitIntent;
                    if (priority->intent == UnitIntent::Keep ||
                        priority->intent == UnitIntent::Upgrade) {
                        progression_sale_context_multiplier = 1.25;
                    } else if (priority->intent == UnitIntent::SellCandidate ||
                               priority->intent == UnitIntent::Replace) {
                        progression_sale_context_multiplier = 0.75;
                    }
                    if (priority->target_star > progression_sold_star &&
                        (priority->relation == composition_intelligence::UnitStrategicRelation::ActiveCore ||
                         priority->relation == composition_intelligence::UnitStrategicRelation::SharedCore)) {
                        progression_sale_context_multiplier = std::min(
                            1.5, progression_sale_context_multiplier * 1.1);
                    }
                    progression_sale_restricted = progression_sale_restricted ||
                        priority->sale_restricted;
                }
            }
        }
        progression_bench_capacity_relieved = type == 5 && success &&
            progression_bench_full_before &&
            std::any_of(this->bench.begin(), this->bench.end(),
                [](const auto& unit) { return !unit.has_value(); });
        const auto unit_progression = RewardManager::calculate_native_unit_progression_reward(
            static_cast<std::int32_t>(type), progression_champion_id,
            progression_copies_before, progression_copies_after,
            progression_sale_context_multiplier, progression_sale_restricted,
            progression_bench_capacity_relieved, success);

        // Refresh the native strategic owners independently from PPO action rewards.
        lobby.refresh_native_strategic_state(player_id);
        // Native board potential deliberately excludes planner fit and all
        // Evaluator outputs; it is one independently audited PPO reward component.
        const double board_quality_after = lobby.board_quality_score(player_id);
        const bool board_quality_evidence_available =
            std::isfinite(board_quality_before) && std::isfinite(board_quality_after);
        const double economic_board_weakness_pressure =
            board_quality_evidence_available
                ? std::max(0.0, -board_quality_before) * 0.10
                : 0.0;
        const double economic_health_pressure = std::clamp(
            1.0 + (100.0 - economic_hp_before) / 200.0 +
                economic_board_weakness_pressure + streak_pressure,
            1.0, 1.5);
        // Capture actual action economics before round income is resolved.
        // Net gold after TFTEngine::step may include income and cannot be used
        // to infer the action's true cost. The measured cost is supplied to the
        // board-quality potential delta; it is never inferred from round income.
        const auto actual_action_cost = type == 5
            ? 0 : std::max<std::int32_t>(0, old_gold - economy.gold);
        const auto actual_sale_proceeds = type == 5
            ? std::max<std::int32_t>(0, economy.gold - old_gold) : 0;
        const auto board_quality_shadow = board_quality_evidence_available && success
            ? RewardManager::calculate_board_quality_shadow_reward(
                board_quality_before, board_quality_after,
                actual_action_cost, static_cast<std::int32_t>(board_quality_stage))
            : 0.0;
        const std::int32_t economic_interest_after =
            lobby.economy_engine.get_interest(economy.gold);
        const double economic_xp_progress_after =
            lobby.economic_xp_progress(economy);
        const std::int32_t economic_xp_to_next_after =
            lobby.economy_engine.get_xp_to_next(economy);
        const double economic_shop_opportunity_after = type == 1
            ? lobby.economic_shop_opportunity_score(player_id) : 0.0;
        const bool economic_action =
            type == 0 || type == 1 || type == 2 || type == 5 || type == 6;
        const bool economic_shop_evidence_available =
            (type != 1 && type != 6) ||
            (lobby.catalog != nullptr && this->shop != nullptr);
        const bool economic_reward_evidence_available =
            success && economic_action && economic_shop_evidence_available &&
            std::isfinite(economic_xp_progress_before) &&
            std::isfinite(economic_xp_progress_after) &&
            std::isfinite(economic_shop_opportunity_before) &&
            std::isfinite(economic_shop_opportunity_after);
        const auto economic_reward = RewardManager::calculate_economic_reward(
            static_cast<std::int32_t>(type),
            economic_interest_before, economic_interest_after,
            economic_xp_progress_before, economic_xp_progress_after,
            economic_shop_opportunity_before, economic_shop_opportunity_after,
            economic_capacity_pressure, economic_health_pressure,
            static_cast<std::int32_t>(lobby.stage),
            economic_reward_evidence_available);
        const auto opportunity_cost = RewardManager::calculate_native_opportunity_cost_reward(
            static_cast<std::int32_t>(type),
            opportunity_selected_value,
            opportunity_forgone_value,
            opportunity_alternatives_considered,
            opportunity_selected_candidate_available,
            opportunity_selected_candidate_available &&
                opportunity_alternatives_considered > 0 &&
                (opportunity_selected_value > 0.0 || opportunity_forgone_value > 0.0),
            success);
        double acquisition_composition_fit = 0.0;
        double acquisition_intent_fit = 0.0;
        double acquisition_board_contribution = 0.0;
        double acquisition_synergy_contribution = 0.0;
        bool acquisition_strategic_evidence_available = false;
        std::int32_t acquisition_unit_relation = -1;
        if (type == 0 && opportunity_selected_candidate_available) {
            const auto& strategic_runtime = lobby.composition_intelligence_players[player_id];
            if (strategic_runtime.planner_outputs_valid &&
                !strategic_runtime.unit_priorities.stale) {
                const auto priority = std::find_if(
                    strategic_runtime.unit_priorities.units.begin(),
                    strategic_runtime.unit_priorities.units.end(),
                    [&](const auto& unit) {
                        return unit.champion_id == opportunity_selected_champion_id;
                    });
                if (priority != strategic_runtime.unit_priorities.units.end() &&
                    std::isfinite(priority->confidence) && priority->confidence >= 0.25) {
                    acquisition_strategic_evidence_available = true;
                    acquisition_unit_relation = static_cast<std::int32_t>(priority->relation);
                    acquisition_composition_fit = priority->target_unit ? 1.0 : 0.0;
                    switch (priority->intent) {
                        case composition_intelligence::UnitIntent::Upgrade: acquisition_intent_fit = 1.0; break;
                        case composition_intelligence::UnitIntent::Seek: acquisition_intent_fit = 0.9; break;
                        case composition_intelligence::UnitIntent::Keep: acquisition_intent_fit = 0.75; break;
                        case composition_intelligence::UnitIntent::Hold: acquisition_intent_fit = 0.5; break;
                        case composition_intelligence::UnitIntent::Replace: acquisition_intent_fit = 0.25; break;
                        case composition_intelligence::UnitIntent::SellCandidate: acquisition_intent_fit = 0.0; break;
                    }
                    acquisition_board_contribution = std::clamp(
                        priority->board_contribution, 0.0, 1.0);
                    acquisition_synergy_contribution = std::clamp(
                        priority->synergy_contribution, 0.0, 1.0);
                }
            }
        }
        const bool acquisition_progress_observed =
            RewardManager::has_observed_acquisition_progress(unit_progression) &&
            unit_progression.champion_id == opportunity_selected_champion_id;
        const bool acquisition_evidence_available =
            opportunity_selected_candidate_available && acquisition_progress_observed;
        const auto acquisition = RewardManager::calculate_native_acquisition_reward(
            static_cast<std::int32_t>(type),
            opportunity_selected_value,
            acquisition_composition_fit,
            acquisition_intent_fit,
            acquisition_board_contribution,
            acquisition_synergy_contribution,
            acquisition_strategic_evidence_available,
            opportunity_selected_candidate_available,
            acquisition_evidence_available,
            success);
        // Acquisition measures absolute copy-progress value. Opportunity cost
        // remains a separate relative comparison against the best forgone offer.
        action_reward = board_quality_shadow + economic_reward.total +
            opportunity_cost.total + acquisition.total + item_assignment_reward +
            unit_progression.total;
        std::string status_reason = "applied";
        if (!success) {
            if (board_capacity_violation) status_reason = "board_capacity_limit";
            else if (anti_loop_blocked) status_reason = "anti_loop_blocked";
            else if (type == 0) status_reason = purchase_rolled_back
                ? "purchase_rolled_back" : "purchase_not_completed";
            else if (type == 1) status_reason = "reroll_not_applied";
            else if (type == 2) status_reason = "xp_purchase_not_applied";
            else if (type == 3) status_reason = "deployment_not_applied";
            else if (type == 4) status_reason = "positioning_not_applied";
            else if (type == 5) status_reason = "sale_not_completed";
            else status_reason = "handler_no_effect";
        }
        return PlayerTransition{
            static_cast<float>(action_reward),
            true,
            success,
            board_capacity_violation,
            actual_action_cost,
            actual_sale_proceeds,
            old_gold,
            economy.gold,
            lobby.economy_engine.get_interest(old_gold),
            lobby.economy_engine.get_interest(economy.gold),
            old_level,
            economy.level,
            old_xp,
            economy.xp,
            bought_upgrade,
            board_quality_evidence_available,
            board_quality_before,
            board_quality_after,
            board_quality_shadow,
            actual_action_cost,
            board_quality_stage,
            economic_reward_evidence_available,
            economic_reward.total,
            economic_reward.interest,
            economic_reward.xp,
            economic_reward.shop_opportunity,
            economic_interest_before,
            economic_interest_after,
            economic_xp_progress_before,
            economic_xp_progress_after,
            economic_xp_to_next_before,
            economic_xp_to_next_after,
            economic_shop_opportunity_before,
            economic_shop_opportunity_after,
            economic_capacity_pressure,
            old_board_count,
            old_level,
            economic_bench_reserve_available,
            economic_hp_before,
            economic_win_streak_before,
            economic_loss_streak_before,
            economic_health_pressure,
            lobby.stage,
            std::move(affected_unit_uuids),
            std::move(status_reason),
            opportunity_cost.evidence_accepted,
            opportunity_cost.evidence_accepted ? opportunity_selected_champion_id : -1,
            opportunity_cost.evidence_accepted ? opportunity_selected_shop_slot : -1,
            opportunity_cost.evidence_accepted ? opportunity_forgone_champion_id : -1,
            opportunity_cost.evidence_accepted ? opportunity_forgone_shop_slot : -1,
            opportunity_cost.evidence_accepted ? opportunity_alternatives_considered : 0,
            opportunity_cost.selected_value,
            opportunity_cost.best_forgone_value,
            opportunity_cost.margin,
            opportunity_cost.total,
            acquisition.evidence_accepted,
            acquisition.evidence_accepted ? opportunity_selected_champion_id : -1,
            acquisition.evidence_accepted ? opportunity_selected_shop_slot : -1,
            acquisition.selected_copy_value,
            acquisition.composition_fit,
            acquisition.intent_fit,
            acquisition.board_contribution,
            acquisition.synergy_contribution,
            acquisition.effective_value,
            acquisition.total,
            unit_progression.evidence_accepted,
            unit_progression.champion_id,
            unit_progression.copies_before_by_star,
            unit_progression.copies_after_by_star,
            unit_progression.progress_before,
            unit_progression.progress_after,
            unit_progression.progress_delta,
            unit_progression.pair_formed,
            unit_progression.pair_broken,
            unit_progression.upgrade_completed,
            unit_progression.upgraded_unit_removed,
            unit_progression.sale_restricted,
            unit_progression.bench_capacity_relieved,
            unit_progression.sale_context_multiplier,
            unit_progression.total,
            acquisition_unit_relation,
            purchase_rolled_back,
            purchase_attempted_cost,
            purchase_refund
        };
}

// Immutable public handle; its payload is an owning snapshot of every
// mutable lobby owner captured at one native decision boundary.
struct TFTEngine::CounterfactualSnapshot {
    std::shared_ptr<const Impl::Snapshot> state;
};

// ============================================================
// CONSTRUTOR E DESTRUTOR
// ============================================================

TFTEngine::TFTEngine(
    std::uint64_t seed,
    std::string catalog_path,
    std::string item_catalog_path
)
    : impl_(
        std::make_unique<Impl>(seed, catalog_path, item_catalog_path)
    ) {
}

TFTEngine::~TFTEngine() = default;

std::shared_ptr<const TFTEngine::CounterfactualSnapshot>
TFTEngine::capture_counterfactual_snapshot() const {
    if (!impl_ || !impl_->pool || !impl_->unit_factory ||
        impl_->decision_sequence == 0) return {};
    auto snapshot = std::make_shared<CounterfactualSnapshot>();
    snapshot->state = std::make_shared<const Impl::Snapshot>(impl_->capture_snapshot());
    return snapshot;
}

bool TFTEngine::restore_counterfactual_snapshot(
    const CounterfactualSnapshot& snapshot
) {
    if (!impl_ || !snapshot.state) return false;
    return impl_->restore_snapshot(*snapshot.state);
}

TFTEngine::TFTEngine(TFTEngine&&) noexcept = default;

TFTEngine& TFTEngine::operator=(TFTEngine&&) noexcept = default;

// ============================================================
// RESET
// ============================================================

ResetResult TFTEngine::reset(
    std::optional<std::uint64_t> seed,
    bool capture_audit_snapshot
) {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    if (seed.has_value()) {
        impl_->seed = *seed;
    }

    ++impl_->episode_id;
    impl_->temporal_event_sequence = 0;
    impl_->temporal_history_truncated = false;
    impl_->temporal_history.clear();
    impl_->latest_board_action_event_ids.fill(std::string{});
    impl_->latest_economic_action_event_ids.fill(std::string{});
    impl_->latest_board_action_sequences.fill(0);
    impl_->latest_economic_action_sequences.fill(0);
    impl_->latest_board_action_rounds.fill(0);
    impl_->latest_economic_action_rounds.fill(0);
    for (auto& cache : impl_->strategic_item_fit_caches)
        if (cache) cache->clear();
    impl_->composition_intelligence_players =
        decltype(impl_->composition_intelligence_players){};
    impl_->composition_intelligence_native_candidates =
        decltype(impl_->composition_intelligence_native_candidates){};
    impl_->composition_intelligence_native_diagnostics =
        decltype(impl_->composition_intelligence_native_diagnostics){};
    impl_->composition_intelligence_sequence = 0;
    impl_->strategic_external_active_identity.fill(std::string{});
    impl_->strategic_external_active_version.fill(0);
    impl_->strategic_planner_commitments = {};
    for (auto& executor : impl_->strategic_action_executors) executor.reset();
    impl_->strategic_context_sequences.fill(0);
    for (auto& evidence : impl_->strategic_board_contribution_evidence) evidence.clear();
    for (auto& evidence : impl_->pending_combat_prediction_evidence) evidence.reset();
    impl_->pending_combat_prediction_events.clear();
    if (!impl_->strategic_audit_path.empty() &&
        impl_->strategic_audit_path.rfind("memory://", 0) != 0) {
        std::error_code remove_error;
        std::filesystem::remove(impl_->strategic_audit_path, remove_error);
    }
    // The unified state machine is a native strategic owner used by PPO;
    // the JSONL sidecar is optional diagnostics, not a runtime activation gate.
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        impl_->strategic_runtimes[i] =
            std::make_unique<strategy::UnifiedStrategicRuntime>(
                impl_->composition_intelligence_players[i].active,
                impl_->strategic_planner_commitments[i],
                impl_->strategic_audit_path);
    }

    impl_->round = 0;
    impl_->stage = 1;
    impl_->done = false;
    impl_->winner_id = std::nullopt;
    impl_->ranking.clear();
    impl_->previous_matchups.clear();
    impl_->matchmaking_rng.seed(impl_->seed + impl_->episode_id);

    // Devolve as ofertas antes de restaurar o pool.
    for (auto& player_env : impl_->player_envs) {
        auto& shop = player_env.shop;
        if (shop) {
            shop->return_current_shop();
        }

        shop.reset();
    }

    impl_->pool->reset();

    impl_->unit_factory =
        std::make_unique<UnitInstanceFactory>(
            *impl_->catalog,
            impl_->seed
        );

    impl_->initialize_players();
    for (auto& player_env : impl_->player_envs) player_env.previous_board_power = 0.0;
    for (auto& player_env : impl_->player_envs) player_env.previous_synergy_score = 0.0;
    for (auto& player_env : impl_->player_envs) player_env.previous_positioning_score = 0.0;
    for (auto& player_env : impl_->player_envs) {
        player_env.strategic_coherence_pending_traits.clear();
        player_env.strategic_coherence_pending_failures = 0;
        player_env.action_efficiency_history.clear();
        player_env.strategic_coherence_episode_id = impl_->episode_id;
    }
    for (auto& player_env : impl_->player_envs) player_env.previous_reward_level = 1;
    for (auto& player_env : impl_->player_envs) player_env.last_combat_reward = 0.0;
    for (auto& player_env : impl_->player_envs) player_env.round_reward_total = 0.0;
    for (auto& player_env : impl_->player_envs) player_env.total_reward = 0.0;
    for (auto& player_env : impl_->player_envs) player_env.placement_reward_given = false;

    ResetResult result{};

    result.observations = impl_->build_observations();
    result.observation_dim = impl_->observation_dim();
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) result.action_masks[i] = impl_->player_envs[i].action_masks;
    result.engine_instance_id = impl_->engine_instance_id;
    result.episode_id = impl_->episode_id;
    if (impl_->decision_sequence == std::numeric_limits<std::uint64_t>::max()) {
        throw std::overflow_error("Sequencia de decisao da Engine esgotada.");
    }
    result.decision_sequence = ++impl_->decision_sequence;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        if (impl_->player_decision_sequences[i] == std::numeric_limits<std::uint64_t>::max()) {
            throw std::overflow_error("Sequencia de decisao do jogador esgotada.");
        }
        result.player_decision_sequences[i] = ++impl_->player_decision_sequences[i];
    }
    if (impl_->audit_snapshot_generation == std::numeric_limits<std::uint64_t>::max())
        throw std::overflow_error("Decision profile batch generation exhausted.");
    const auto profile_batch_id = ++impl_->audit_snapshot_generation;
    auto decision_state = std::make_shared<NativeDecisionState>();
    decision_state->semantic_projection = capture_semantic_projection(profile_batch_id);
    decision_state->action_masks = result.action_masks;
    if (capture_audit_snapshot) {
        decision_state->audit_snapshot = std::make_shared<AuditSnapshot>(
            this->capture_audit_snapshot(profile_batch_id));
    }
    result.native_decision_state = std::move(decision_state);

    return result;
}

// ============================================================
// STEP
// ============================================================

std::array<ActionOutcomeEvent, kPlayersPerLobby> TFTEngine::validate_actions(
    const std::array<PlayerAction, kPlayersPerLobby>& actions
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();

    auto effective_actions = actions;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        const auto* pending_anvil = impl_->player_envs[i].item_engine
            ? impl_->player_envs[i].item_engine->pending_anvil() : nullptr;
        if (impl_->round_finished[i] && pending_anvil == nullptr)
            effective_actions[i].values = {6, 0, 0, 0, 0, 0};
    }

    std::array<ActionOutcomeEvent, kPlayersPerLobby> events{};
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        auto& event = events[i];
        event.engine_instance_id = impl_->engine_instance_id;
        event.episode_id = impl_->episode_id;
        event.player_id = static_cast<std::int32_t>(i);
        event.source_player_decision_sequence = impl_->player_decision_sequences[i];
        event.outcome_player_decision_sequence = impl_->player_decision_sequences[i];
        event.event_sequence = static_cast<std::uint64_t>(i);
        event.event_id = impl_->engine_instance_id + "/episode/" +
            std::to_string(impl_->episode_id) + "/decision/" +
            std::to_string(impl_->player_decision_sequences[i]) + "/player/" +
            std::to_string(i) + "/preflight";
        event.requested_action = actions[i].values;
        event.normalized_action = actions[i].values;
        event.effective_action = effective_actions[i].values;
        event.action_type = effective_actions[i].values[0];
        switch (event.action_type) {
            case 0: event.action_family = "purchase"; break;
            case 1: event.action_family = "reroll"; break;
            case 2: event.action_family = "xp_purchase"; break;
            case 3: event.action_family = "deploy"; break;
            case 4: event.action_family = "positioning"; break;
            case 5: event.action_family = "sale"; break;
            case 6: event.action_family = "pass"; break;
            case 7:
            case 8: event.action_family = "item_action"; break;
            default: event.action_family = "unknown"; break;
        }
        event.mask_permitted = false;
        event.preflight_accepted = false;
        event.handler_applied = false;
        event.decision_advanced = false;
        try {
            if (impl_->done) throw std::invalid_argument("lobby_finished");
            impl_->validate_action(effective_actions[i]);
            event.mask_permitted = impl_->action_mask_permitted(i, effective_actions[i]);
            impl_->validate_action_against_masks(i, effective_actions[i]);
            event.preflight_accepted = true;
            event.status_reason = "preflight_accepted";
        } catch (const std::exception& error) {
            event.status_reason = "preflight_rejected";
            event.status_detail = error.what();
        }
        event.execution_status = event.preflight_accepted ? "not_executed" : "rejected";
    }
    return events;
}


StepResult TFTEngine::step(
    const std::array<PlayerAction, kPlayersPerLobby>& actions,
    bool timer_enabled,
    bool timer_expired,
    bool capture_audit_snapshot
) {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    if (impl_->done) {
        throw std::runtime_error(
            "A partida ja foi encerrada. Execute reset()."
        );
    }

    // Keep transition provenance tied to the round whose actions/rewards this step resolves.
    // impl_->round may advance before StepResult publication, so capture the identity first.
    const auto step_round_number = impl_->round + 1;

    const auto temporal_sequence_before_step = impl_->temporal_event_sequence;

    // No treinamento, um jogador só encerra suas decisões após 10 ações.
    // PASS conta como ação, mas não encerra a preparação antecipadamente.
    // No viewer, o temporizador controla a fase e o limite de ações fica desativado.
    auto effective_actions = actions;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        // A finished player normally idles with PASS, but a pending anvil is
        // a forced decision that must be resolved before preparation can end.
        // Do not overwrite that legal choice with PASS: the action mask has
        // intentionally disabled PASS while the anvil is pending.
        const auto* pending_anvil = impl_->player_envs[i].item_engine
            ? impl_->player_envs[i].item_engine->pending_anvil() : nullptr;
        if (impl_->round_finished[i] && pending_anvil == nullptr) {
            effective_actions[i].values = {6, 0, 0, 0, 0, 0};
        }
    }

    // Preflight em duas fases: valida limites e disponibilidade semântica
    // de todas as ações antes de executar a primeira. Se qualquer ação for
    // impossível, o lote falha sem alterar ouro, unidades ou posições.
    for (const auto& action : effective_actions) {
        impl_->validate_action(action);
    }
    for (std::size_t i = 0; i < actions.size(); ++i) {
        impl_->validate_action_against_masks(i, effective_actions[i]);
    }

    // ========================================================
    // AÇÕES DE LOJA, ECONOMIA E MOVIMENTAÇÃO
    // ========================================================

    struct NativeStrategicProfile {
        bool valid{false};
        std::vector<std::string> active_traits;
        std::string board_fingerprint;
        std::size_t board_count{0};
        std::size_t equipped_item_count{0};
        std::size_t upgraded_unit_count{0};
        std::size_t actionable_trait_alternatives{0};
        std::int32_t gold{0};
        std::int32_t level{0};
        double hp{100.0};
        std::uint32_t stage{1};
    };
    const auto capture_native_strategic_profile = [&](std::size_t player_id, bool before_action, bool evaluate_candidates) {
        NativeStrategicProfile profile{};
        const bool measure_capture = impl_->strategic_profile_metrics_enabled;
        const auto capture_started = measure_capture ? std::chrono::steady_clock::now() : std::chrono::steady_clock::time_point{};
        if (player_id >= kPlayersPerLobby || !impl_->catalog) return profile;
        std::vector<strategy::ChampionTraitEntry> trait_entries;
        std::vector<std::string> board_units;
        const auto& player = impl_->player_envs[player_id];
        profile.gold = player.economy.gold;
        profile.level = player.economy.level;
        profile.hp = static_cast<double>(player.info.hp);
        profile.stage = impl_->stage;
        profile.valid = profile.gold >= 0 && profile.level >= 1 &&
            std::isfinite(profile.hp) && profile.hp >= 0.0 && profile.hp <= 100.0 &&
            profile.stage >= 1 && player.shop != nullptr;
        std::unordered_set<std::int32_t> board_champions;
        for (const auto& slot : player.board) {
            if (!slot) continue;
            ++profile.board_count;
            if (slot->star > 1) ++profile.upgraded_unit_count;
            const auto* definition = impl_->catalog->find_by_id(slot->champion_internal_id);
            if (!definition) { profile.valid = false; continue; }
            board_champions.insert(slot->champion_internal_id);
            std::string unit_identity = std::to_string(slot->champion_internal_id) + ":" +
                std::to_string(slot->star) + ":" + slot->uuid;
            auto traits = definition->traits;
            for (const auto& item : slot->items) {
                ++profile.equipped_item_count;
                if (!item.grants_trait.empty() &&
                    std::find(traits.begin(), traits.end(), item.grants_trait) == traits.end())
                    traits.push_back(item.grants_trait);
                unit_identity += ":" + item.api_name + ":" + item.grants_trait;
            }
            board_units.push_back(std::move(unit_identity));
            trait_entries.emplace_back(slot->champion_internal_id, std::move(traits));
        }
        std::sort(board_units.begin(), board_units.end());
        for (const auto& unit : board_units) profile.board_fingerprint += unit + "|";
        // Match the Engine's canonical unique-champion semantics and actual trait milestones.
        const auto trait_counts = strategy::count_unique_champion_traits(trait_entries);
        if (measure_capture) ++impl_->strategic_profile_capture_metrics.trait_recalculations;
        for (const auto& entry : trait_counts) {
            const auto milestones = impl_->trait_milestones.find(entry.first);
            if (milestones == impl_->trait_milestones.end()) { profile.valid = false; continue; }
            if (std::any_of(milestones->second.begin(), milestones->second.end(),
                [&](int milestone) { return entry.second >= milestone; }))
                profile.active_traits.push_back(entry.first);
        }
        std::sort(profile.active_traits.begin(), profile.active_traits.end());
        // Count affordable shop/bench alternatives that would actually complete a trait milestone.
        // A candidate is a single additional unique champion. Apply its trait
        // contribution as a delta over the already-computed board counts instead
        // of rebuilding and recounting the complete board for every bench/shop slot.
        const auto completes_trait = [&](std::int32_t champion_id, const std::vector<std::string>& candidate_traits) {
            if (board_champions.count(champion_id) != 0) return false;
            std::unordered_map<std::string, int> candidate_additions;
            for (const auto& trait : candidate_traits) {
                const auto milestones = impl_->trait_milestones.find(trait);
                if (milestones == impl_->trait_milestones.end()) continue;
                const auto before = trait_counts.find(trait);
                const int previous_count = before == trait_counts.end() ? 0 : before->second;
                const int candidate_count = previous_count + ++candidate_additions[trait];
                if (std::any_of(milestones->second.begin(), milestones->second.end(),
                    [&](int milestone) { return previous_count < milestone && candidate_count >= milestone; }))
                    return true;
            }
            return false;
        };
        if (evaluate_candidates) {
            for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
                if (!player.bench[slot]) continue;
                const auto& unit = *player.bench[slot];
                const auto* definition = impl_->catalog->find_by_id(unit.champion_internal_id);
                if (!definition) { profile.valid = false; continue; }
                auto traits = definition->traits;
                for (const auto& item : unit.items)
                    if (!item.grants_trait.empty() && std::find(traits.begin(), traits.end(), item.grants_trait) == traits.end())
                        traits.push_back(item.grants_trait);
                if (measure_capture) ++impl_->strategic_profile_capture_metrics.candidate_evaluations;
                if (completes_trait(unit.champion_internal_id, traits)) ++profile.actionable_trait_alternatives;
            }
            if (player.shop) {
                for (std::int32_t slot = 0; slot < static_cast<std::int32_t>(kShopSlots); ++slot) {
                    const auto* offer = player.shop->get_unit(slot);
                    if (!offer) continue;
                    const auto* definition = impl_->catalog->find_by_id(offer->champion_internal_id);
                    if (!definition) { profile.valid = false; continue; }
                    if (profile.gold >= definition->cost) {
                        if (measure_capture) ++impl_->strategic_profile_capture_metrics.candidate_evaluations;
                        if (completes_trait(offer->champion_internal_id, definition->traits))
                            ++profile.actionable_trait_alternatives;
                    }
                }
            }
        }
        if (measure_capture) {
            const auto elapsed = static_cast<std::uint64_t>(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now() - capture_started).count());
            auto& metrics = impl_->strategic_profile_capture_metrics;
            ++metrics.calls;
            metrics.total_nanoseconds += elapsed;
            if (before_action) { ++metrics.before_calls; metrics.before_nanoseconds += elapsed; }
            else { ++metrics.after_calls; metrics.after_nanoseconds += elapsed; }
        }
        return profile;
    };

    std::array<float, kPlayersPerLobby> round_rewards{};
    std::array<float, kPlayersPerLobby> action_rewards{};
    std::array<float, kPlayersPerLobby> combat_rewards{};
    std::array<float, kPlayersPerLobby> placement_rewards{};
    std::array<bool, kPlayersPerLobby> capacity_violations{};
    std::array<std::int32_t, kPlayersPerLobby> action_costs{};
    std::array<std::int32_t, kPlayersPerLobby> sale_proceeds{};
    std::array<std::int32_t, kPlayersPerLobby> gold_before_actions{};
    std::array<std::int32_t, kPlayersPerLobby> gold_after_actions{};
    std::array<std::int32_t, kPlayersPerLobby> interest_before_actions{};
    std::array<std::int32_t, kPlayersPerLobby> interest_after_actions{};
    std::array<std::int32_t, kPlayersPerLobby> level_before_actions{};
    std::array<std::int32_t, kPlayersPerLobby> level_after_actions{};
    std::array<std::int32_t, kPlayersPerLobby> xp_before_actions{};
    std::array<std::int32_t, kPlayersPerLobby> xp_after_actions{};
    std::array<ActionExecutionTrace, kPlayersPerLobby> action_traces{};
    std::array<ActionOutcomeEvent, kPlayersPerLobby> action_outcomes{};
    std::array<bool, kPlayersPerLobby> alive_before_step{};
    std::array<float, kPlayersPerLobby> hp_before_step{};
    std::array<std::string, kPlayersPerLobby> composition_before_step{};
    std::array<std::uint64_t, kPlayersPerLobby> composition_version_before_step{};
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        alive_before_step[i] = impl_->player_envs[i].info.alive;
        hp_before_step[i] = impl_->player_envs[i].info.hp;
        const auto active = impl_->composition_intelligence_players[i].active.current();
        if (active) {
            composition_before_step[i] = active->candidate.composition_id;
            composition_version_before_step[i] = active->version;
        }
    }
    std::vector<std::string> item_action_events;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        auto& trace = action_traces[i];
        trace.player_id = static_cast<std::int32_t>(i);
        trace.requested_action = actions[i].values;
        trace.effective_action = effective_actions[i].values;
        const bool was_overridden = trace.requested_action != trace.effective_action;
        if (impl_->player_decision_sequences[i] ==
            std::numeric_limits<std::uint64_t>::max()) {
            throw std::overflow_error("Sequencia temporal do jogador esgotada.");
        }
        auto& player_env = impl_->player_envs[i];
        const auto& effective = effective_actions[i].values;
        ActionOutcomeEvent outcome;
        outcome.engine_instance_id = impl_->engine_instance_id;
        outcome.episode_id = impl_->episode_id;
        outcome.event_id = impl_->engine_instance_id + "/episode/" +
            std::to_string(impl_->episode_id) + "/decision/" +
            std::to_string(impl_->player_decision_sequences[i]) + "/player/" +
            std::to_string(i) + "/action";
        outcome.player_id = static_cast<std::int32_t>(i);
        outcome.source_player_decision_sequence = impl_->player_decision_sequences[i];
        outcome.outcome_player_decision_sequence = impl_->player_decision_sequences[i] + 1;
        outcome.event_sequence = static_cast<std::uint64_t>(i);
        outcome.action_type = effective[0];
        if (effective[0] == 1 && player_env.shop) {
            for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                const auto* offer = player_env.shop->get_unit(static_cast<std::int32_t>(slot));
                if (offer) outcome.shop_offer_uuids_before[slot] = offer->uuid;
            }
        }
        outcome.requested_action = actions[i].values;
        outcome.normalized_action = actions[i].values;
        outcome.effective_action = effective;
        outcome.mask_permitted = impl_->action_mask_permitted(i, effective_actions[i]);
        outcome.preflight_accepted = true; // both native preflight passes completed for the entire batch
        outcome.decision_advanced = true;
        switch (effective[0]) {
            case 0: {
                outcome.action_family = "purchase";
                if (player_env.shop) {
                    const auto* offer = player_env.shop->get_unit(effective[1]);
                    if (offer) {
                        outcome.catalog_champion_id = offer->champion_internal_id;
                        outcome.candidate_unit_uuids.push_back(offer->uuid);
                    }
                }
                break;
            }
            case 1:
                outcome.action_family = "reroll";
                if (player_env.shop) {
                    for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                        const auto* offer = player_env.shop->get_unit(static_cast<std::int32_t>(slot));
                        if (offer) outcome.candidate_unit_uuids.push_back(offer->uuid);
                    }
                }
                break;
            case 2: outcome.action_family = "xp_purchase"; break;
            case 3:
                outcome.action_family = "deploy";
                outcome.positioning_source_slot = static_cast<std::int32_t>(kBoardSlots) + effective[2];
                outcome.positioning_target_slot = effective[3];
                if (effective[2] >= 0 && static_cast<std::size_t>(effective[2]) < player_env.bench.size() && player_env.bench[effective[2]]) {
                    outcome.positioning_source_uuid_before = player_env.bench[effective[2]]->uuid;
                    outcome.candidate_unit_uuids.push_back(player_env.bench[effective[2]]->uuid);
                }
                if (effective[3] >= 0 && static_cast<std::size_t>(effective[3]) < player_env.board.size() && player_env.board[effective[3]]) {
                    outcome.positioning_target_uuid_before = player_env.board[effective[3]]->uuid;
                    outcome.candidate_unit_uuids.push_back(player_env.board[effective[3]]->uuid);
                }
                break;
            case 4:
                outcome.action_family = "positioning";
                outcome.positioning_source_slot = effective[4];
                outcome.positioning_target_slot = effective[5];
                if (effective[4] >= 0 && static_cast<std::size_t>(effective[4]) < player_env.board.size() && player_env.board[effective[4]]) {
                    outcome.positioning_source_uuid_before = player_env.board[effective[4]]->uuid;
                    outcome.candidate_unit_uuids.push_back(player_env.board[effective[4]]->uuid);
                }
                if (effective[5] >= 0 && static_cast<std::size_t>(effective[5]) < player_env.board.size() && player_env.board[effective[5]]) {
                    outcome.positioning_target_uuid_before = player_env.board[effective[5]]->uuid;
                    outcome.candidate_unit_uuids.push_back(player_env.board[effective[5]]->uuid);
                }
                break;
            case 5:
                outcome.action_family = "sale";
                if (effective[2] >= 0 && static_cast<std::size_t>(effective[2]) < player_env.bench.size() && player_env.bench[effective[2]])
                    outcome.candidate_unit_uuids.push_back(player_env.bench[effective[2]]->uuid);
                break;
            case 6: outcome.action_family = "pass"; break;
            case 7:
            case 8: {
                outcome.action_family = "item_action";
                const bool pending_anvil = effective[0] == 7 && player_env.item_engine && player_env.item_engine->has_pending_anvil();
                const auto target = effective[0] == 7 ? effective[2] : effective[3];
                if (!pending_anvil && target >= 0) {
                    if (static_cast<std::size_t>(target) < player_env.board.size() && player_env.board[target])
                        outcome.candidate_unit_uuids.push_back(player_env.board[target]->uuid);
                    else {
                        const auto bench_slot = static_cast<std::size_t>(target) - kBoardSlots;
                        if (bench_slot < player_env.bench.size() && player_env.bench[bench_slot])
                            outcome.candidate_unit_uuids.push_back(player_env.bench[bench_slot]->uuid);
                    }
                }
                break;
            }
            default: outcome.action_family = "unknown"; break;
        }
        const auto action_type = effective_actions[i].values[0];
        const bool strategic_profile_inputs_unchanged = action_type == 4 || action_type == 6;
        const auto strategic_profile_before = capture_native_strategic_profile(i, true, true);
        auto transition = player_env.step(*impl_, i, effective_actions[i]);
        // Position-only actions and PASS do not change any field represented by
        // NativeStrategicProfile: board identity is slot-independent, while
        // traits, bench/shop alternatives, economy and item evidence are intact.
        // Reuse the immutable pre-action snapshot rather than walking the state again.
        const auto strategic_profile_after = strategic_profile_inputs_unchanged
            ? strategic_profile_before
            : capture_native_strategic_profile(i, false, true);
        if (player_env.strategic_coherence_episode_id != impl_->episode_id) {
            player_env.strategic_coherence_pending_traits.clear();
            player_env.strategic_coherence_pending_failures = 0;
            player_env.strategic_coherence_episode_id = impl_->episode_id;
        }
        const bool strategic_board_changed = strategic_profile_before.board_fingerprint != strategic_profile_after.board_fingerprint;
        const bool strategic_evidence_available = transition.action_succeeded &&
            strategic_profile_before.valid && strategic_profile_after.valid &&
            strategic_profile_before.board_count >= 2 && strategic_profile_after.board_count >= 2;
        std::size_t strategic_gained_traits = 0, strategic_lost_traits = 0;
        for (const auto& trait : strategic_profile_after.active_traits)
            if (std::find(strategic_profile_before.active_traits.begin(), strategic_profile_before.active_traits.end(), trait) == strategic_profile_before.active_traits.end()) ++strategic_gained_traits;
        for (const auto& trait : strategic_profile_before.active_traits)
            if (std::find(strategic_profile_after.active_traits.begin(), strategic_profile_after.active_traits.end(), trait) == strategic_profile_after.active_traits.end()) ++strategic_lost_traits;
        if (strategic_evidence_available && strategic_board_changed) {
            if (strategic_gained_traits > 0 || !strategic_profile_after.active_traits.empty()) {
                player_env.strategic_coherence_pending_traits.clear();
                player_env.strategic_coherence_pending_failures = 0;
            } else if (player_env.strategic_coherence_pending_failures > 0 &&
                       player_env.strategic_coherence_pending_traits.empty()) {
                ++player_env.strategic_coherence_pending_failures;
            } else if (strategic_lost_traits > 0 && strategic_profile_after.active_traits.empty()) {
                player_env.strategic_coherence_pending_traits.clear();
                player_env.strategic_coherence_pending_failures = 1;
            }
        }
        const bool strategic_unproductive_pivot_confirmed = strategic_evidence_available && strategic_board_changed &&
            strategic_profile_after.active_traits.empty() && strategic_profile_after.actionable_trait_alternatives > 0 &&
            player_env.strategic_coherence_pending_failures == 2;
        const bool strategic_nonviable_persistence_confirmed = strategic_evidence_available && strategic_board_changed &&
            strategic_profile_after.active_traits.empty() && strategic_profile_after.actionable_trait_alternatives > 0 &&
            player_env.strategic_coherence_pending_failures >= 3;
        const auto strategic_coherence = RewardManager::calculate_native_strategic_coherence_reward(
            strategic_profile_before.active_traits, strategic_profile_after.active_traits,
            strategic_evidence_available, strategic_board_changed,
            strategic_unproductive_pivot_confirmed, strategic_nonviable_persistence_confirmed);
        transition.action_reward += static_cast<float>(strategic_coherence.total);
        outcome.strategic_coherence_contract_id = "tft.ppo.strategic-coherence";
        outcome.strategic_coherence_contract_version = 1;
        outcome.strategic_coherence_evidence_available = strategic_evidence_available;
        outcome.strategic_gold_before = strategic_profile_before.gold;
        outcome.strategic_gold_after = strategic_profile_after.gold;
        outcome.strategic_level_before = strategic_profile_before.level;
        outcome.strategic_level_after = strategic_profile_after.level;
        outcome.strategic_hp_before = strategic_profile_before.hp;
        outcome.strategic_hp_after = strategic_profile_after.hp;
        outcome.strategic_stage = strategic_profile_after.stage;
        outcome.strategic_equipped_item_count = strategic_profile_after.equipped_item_count;
        outcome.strategic_upgraded_unit_count = strategic_profile_after.upgraded_unit_count;
        outcome.strategic_actionable_trait_alternatives_before = strategic_profile_before.actionable_trait_alternatives;
        outcome.strategic_actionable_trait_alternatives_after = strategic_profile_after.actionable_trait_alternatives;
        outcome.strategic_traits_before = strategic_profile_before.active_traits;
        outcome.strategic_traits_after = strategic_profile_after.active_traits;
        outcome.strategic_board_changed = strategic_board_changed;
        outcome.strategic_unproductive_pivot_confirmed = strategic_unproductive_pivot_confirmed;
        outcome.strategic_nonviable_persistence_confirmed = strategic_nonviable_persistence_confirmed;
        outcome.strategic_coherence_continuity = strategic_coherence.continuity;
        outcome.strategic_coherence_justified_pivot = strategic_coherence.justified_pivot;
        outcome.strategic_coherence_unproductive_pivot = strategic_coherence.unproductive_pivot;
        outcome.strategic_coherence_nonviable_persistence = strategic_coherence.nonviable_persistence;
        outcome.strategic_coherence_reward = strategic_coherence.total;
        outcome.opportunity_cost_contract_id = "tft.ppo.opportunity-cost-native";
        outcome.opportunity_cost_contract_version = 1;
        outcome.opportunity_cost_evidence_available = transition.opportunity_cost_evidence_available;
        outcome.opportunity_cost_selected_champion_id = transition.opportunity_selected_champion_id;
        outcome.opportunity_cost_selected_shop_slot = transition.opportunity_selected_shop_slot;
        outcome.opportunity_cost_forgone_champion_id = transition.opportunity_forgone_champion_id;
        outcome.opportunity_cost_forgone_shop_slot = transition.opportunity_forgone_shop_slot;
        outcome.opportunity_cost_alternatives_considered = transition.opportunity_alternatives_considered;
        outcome.opportunity_cost_selected_value = transition.opportunity_selected_value;
        outcome.opportunity_cost_forgone_value = transition.opportunity_forgone_value;
        outcome.opportunity_cost_margin = transition.opportunity_margin;
        outcome.opportunity_cost_reward = transition.opportunity_cost_reward;
        outcome.acquisition_reward_contract_id = "tft.ppo.acquisition-native";
        outcome.acquisition_reward_contract_version = 1;
        outcome.acquisition_reward_evidence_available = transition.acquisition_reward_evidence_available;
        outcome.acquisition_reward_champion_id = transition.acquisition_champion_id;
        outcome.acquisition_reward_shop_slot = transition.acquisition_shop_slot;
        outcome.acquisition_reward_selected_copy_value = transition.acquisition_selected_copy_value;
        outcome.acquisition_reward_composition_fit = transition.acquisition_composition_fit;
        outcome.acquisition_reward_intent_fit = transition.acquisition_intent_fit;
        outcome.acquisition_reward_board_contribution = transition.acquisition_board_contribution;
        outcome.acquisition_reward_synergy_contribution = transition.acquisition_synergy_contribution;
        outcome.acquisition_reward_effective_value = transition.acquisition_effective_value;
        outcome.acquisition_reward = transition.acquisition_reward;
        outcome.acquisition_unit_relation = transition.acquisition_unit_relation;
        outcome.purchase_rolled_back = transition.purchase_rolled_back;
        outcome.purchase_attempted_cost = transition.purchase_attempted_cost;
        outcome.purchase_refund = transition.purchase_refund;
        outcome.unit_progression_contract_id = "tft.ppo.unit-progression-native";
        outcome.unit_progression_contract_version = 1;
        outcome.unit_progression_evidence_available = transition.unit_progression_evidence_available;
        outcome.unit_progression_champion_id = transition.unit_progression_champion_id;
        outcome.unit_progression_copies_before_by_star = transition.unit_progression_copies_before;
        outcome.unit_progression_copies_after_by_star = transition.unit_progression_copies_after;
        outcome.unit_progression_progress_before = transition.unit_progression_progress_before;
        outcome.unit_progression_progress_after = transition.unit_progression_progress_after;
        outcome.unit_progression_progress_delta = transition.unit_progression_progress_delta;
        outcome.unit_progression_pair_formed = transition.unit_progression_pair_formed;
        outcome.unit_progression_pair_broken = transition.unit_progression_pair_broken;
        outcome.unit_progression_upgrade_completed = transition.unit_progression_upgrade_completed;
        outcome.unit_progression_upgraded_unit_removed = transition.unit_progression_upgraded_unit_removed;
        outcome.unit_progression_sale_restricted = transition.unit_progression_sale_restricted;
        outcome.unit_progression_bench_capacity_relieved = transition.unit_progression_bench_capacity_relieved;
        outcome.unit_progression_sale_context_multiplier = transition.unit_progression_sale_context_multiplier;
        outcome.unit_progression_reward = transition.unit_progression_reward;
        trace.handler_applied = transition.action_succeeded;
        trace.status_reason = !transition.acted
            ? (transition.status_reason.empty() ? "not_processed" : transition.status_reason)
            : (was_overridden
                ? (transition.action_succeeded ? "overridden_and_applied" : "overridden_not_applied")
                : (transition.status_reason.empty()
                    ? (transition.action_succeeded ? "applied" : "not_applied_by_action_handler")
                    : transition.status_reason));
        outcome.handler_applied = transition.action_succeeded;
        outcome.status_reason = trace.status_reason;
        outcome.gold_before = transition.gold_before_action;
        outcome.gold_after = transition.gold_after_action;
        outcome.gold_delta = transition.gold_after_action - transition.gold_before_action;
        outcome.xp_before = transition.xp_before_action;
        outcome.xp_after = transition.xp_after_action;
        outcome.level_before = transition.level_before_action;
        outcome.level_after = transition.level_after_action;
        outcome.action_cost = transition.action_cost;
        outcome.sale_proceeds = transition.sale_proceeds;
        outcome.auto_merge = transition.auto_merge;
        outcome.affected_unit_uuids = transition.affected_unit_uuids;
        if (outcome.action_type == 1 && player_env.shop) {
            for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
                const auto* offer = player_env.shop->get_unit(static_cast<std::int32_t>(slot));
                if (offer) outcome.shop_offer_uuids_after[slot] = offer->uuid;
            }
        }
        if (outcome.action_type == 3) {
            const auto source = outcome.positioning_source_slot - static_cast<std::int32_t>(kBoardSlots);
            const auto target = outcome.positioning_target_slot;
            if (source >= 0 && static_cast<std::size_t>(source) < player_env.bench.size() && player_env.bench[source])
                outcome.positioning_source_uuid_after = player_env.bench[source]->uuid;
            if (target >= 0 && static_cast<std::size_t>(target) < player_env.board.size() && player_env.board[target])
                outcome.positioning_target_uuid_after = player_env.board[target]->uuid;
        } else if (outcome.action_type == 4) {
            const auto source = outcome.positioning_source_slot;
            const auto target = outcome.positioning_target_slot;
            if (source >= 0 && static_cast<std::size_t>(source) < player_env.board.size() && player_env.board[source])
                outcome.positioning_source_uuid_after = player_env.board[source]->uuid;
            if (target >= 0 && static_cast<std::size_t>(target) < player_env.board.size() && player_env.board[target])
                outcome.positioning_target_uuid_after = player_env.board[target]->uuid;
        }
        if (transition.economic_reward_evidence_available) {
            outcome.economic_reward_contract_id = "tft.ppo.economic-contextual";
            outcome.economic_reward_contract_version = 1;
            outcome.economic_reward_evidence_available = true;
            outcome.economic_reward = transition.economic_reward;
            outcome.economic_interest_reward = transition.economic_interest_reward;
            outcome.economic_xp_reward = transition.economic_xp_reward;
            outcome.economic_shop_opportunity_reward = transition.economic_shop_opportunity_reward;
            outcome.economic_interest_before = transition.economic_interest_before;
            outcome.economic_interest_after = transition.economic_interest_after;
            outcome.economic_xp_progress_before = transition.economic_xp_progress_before;
            outcome.economic_xp_progress_after = transition.economic_xp_progress_after;
            outcome.economic_xp_to_next_before = transition.economic_xp_to_next_before;
            outcome.economic_xp_to_next_after = transition.economic_xp_to_next_after;
            outcome.economic_shop_opportunity_before = transition.economic_shop_opportunity_before;
            outcome.economic_shop_opportunity_after = transition.economic_shop_opportunity_after;
            outcome.economic_capacity_pressure = transition.economic_capacity_pressure;
            outcome.economic_board_count_before = transition.economic_board_count_before;
            outcome.economic_level_before = transition.economic_level_before;
            outcome.economic_bench_reserve_available = transition.economic_bench_reserve_available;
            outcome.economic_hp_before = transition.economic_hp_before;
            outcome.economic_win_streak_before = transition.economic_win_streak_before;
            outcome.economic_loss_streak_before = transition.economic_loss_streak_before;
            outcome.economic_health_pressure = transition.economic_health_pressure;
            outcome.economic_stage = transition.economic_stage;
        }
        if (transition.board_quality_evidence_available) {
            outcome.board_quality_contract_id = "tft.ppo.board-quality-shadow";
            outcome.board_quality_contract_version = 1;
            outcome.board_quality_evidence_available = true;
            outcome.board_quality_score_before = transition.board_quality_score_before;
            outcome.board_quality_score_after = transition.board_quality_score_after;
            outcome.board_quality_shadow_reward = transition.board_quality_shadow_reward;
            outcome.board_quality_action_cost = transition.board_quality_action_cost;
            outcome.board_quality_stage = transition.board_quality_stage;
        }
        outcome.execution_status = transition.action_succeeded
            ? "applied"
            : (!transition.affected_unit_uuids.empty()
                ? "partial"
                : (trace.status_reason == "player_eliminated" ? "not_processed" : "no_effect"));
        outcome.item_action_kind = player_env.last_item_action.kind;
        outcome.item_id = player_env.last_item_action.item_id;
        outcome.item_assignment_evidence_available =
            player_env.last_item_action.assignment_evidence_available;
        outcome.item_assignment_immediate_strength = player_env.last_item_action.immediate_strength;
        outcome.item_assignment_composition_fit = player_env.last_item_action.composition_fit;
        outcome.item_assignment_role_alignment = player_env.last_item_action.role_alignment;
        outcome.item_assignment_stage = static_cast<std::uint32_t>(impl_->stage);
        outcome.item_assignment_reward = player_env.last_item_action.assignment_reward;
        outcome.first_component_id = player_env.last_item_action.first_component;
        outcome.second_component_id = player_env.last_item_action.second_component;

        // Identity includes action parameters, native candidate/unit identities
        // and the decision's economy state. This prevents a failed attempt in a
        // changed state from being conflated with an earlier no-effect action.
        std::string efficiency_signature;
        const auto append_efficiency_token = [&](const std::string& token) {
            efficiency_signature += std::to_string(token.size());
            efficiency_signature.push_back(':');
            efficiency_signature += token;
            efficiency_signature.push_back('|');
        };
        append_efficiency_token(std::to_string(outcome.action_type));
        for (const auto component : outcome.effective_action)
            append_efficiency_token(std::to_string(component));
        append_efficiency_token(std::to_string(transition.gold_before_action));
        append_efficiency_token(std::to_string(transition.xp_before_action));
        append_efficiency_token(std::to_string(transition.level_before_action));
        append_efficiency_token(std::to_string(outcome.catalog_champion_id));
        for (const auto& uuid : outcome.candidate_unit_uuids)
            append_efficiency_token(uuid);
        if (outcome.action_type == 7 || outcome.action_type == 8) {
            append_efficiency_token(outcome.item_action_kind);
            append_efficiency_token(outcome.item_id);
            append_efficiency_token(outcome.first_component_id);
            append_efficiency_token(outcome.second_component_id);
        }
        const bool efficiency_no_effect_evidence =
            outcome.execution_status == "no_effect" &&
            transition.acted && !transition.action_succeeded &&
            transition.affected_unit_uuids.empty() &&
            !transition.board_capacity_violation &&
            transition.status_reason != "anti_loop_blocked" &&
            !was_overridden && outcome.action_type != 6 &&
            outcome.mask_permitted && outcome.preflight_accepted &&
            transition.status_reason != "player_eliminated" &&
            transition.status_reason != "preflight_rejected" &&
            transition.status_reason != "action_mask_blocked" &&
            transition.status_reason != "invalid_action";
        std::uint32_t prior_exact_no_effect_repeats = 0;
        for (auto previous = player_env.action_efficiency_history.rbegin();
             previous != player_env.action_efficiency_history.rend(); ++previous) {
            if (previous->signature != efficiency_signature) continue;
            if (!previous->no_effect || previous->reason != transition.status_reason) break;
            ++prior_exact_no_effect_repeats;
        }
        const auto action_efficiency = RewardManager::calculate_action_efficiency_reward(
            prior_exact_no_effect_repeats, efficiency_no_effect_evidence);
        transition.action_reward += static_cast<float>(action_efficiency.total);
        outcome.action_efficiency_contract_id = "tft.ppo.action-efficiency";
        outcome.action_efficiency_contract_version = ActionEfficiencyRewardBreakdown::kVersion;
        outcome.action_efficiency_evidence_available = action_efficiency.evidence_accepted;
        outcome.action_efficiency_prior_repeats = action_efficiency.prior_repeats;
        outcome.action_efficiency_reward = action_efficiency.total;
        player_env.action_efficiency_history.push_back(
            {std::move(efficiency_signature), efficiency_no_effect_evidence, transition.status_reason});
        constexpr std::size_t kActionEfficiencyHistoryCapacity = 8;
        while (player_env.action_efficiency_history.size() > kActionEfficiencyHistoryCapacity)
            player_env.action_efficiency_history.pop_front();

        action_outcomes[i] = std::move(outcome);
        TemporalEvent action_event;
        action_event.event_type = "action_outcome";
        action_event.event_id = action_outcomes[i].event_id;
        action_event.scope = "player";
        action_event.player_id = static_cast<std::int32_t>(i);
        action_event.round = impl_->round + 1;
        action_event.stage = impl_->stage;
        action_event.source_player_decision_sequence = action_outcomes[i].source_player_decision_sequence;
        action_event.observed_player_decision_sequence = action_outcomes[i].outcome_player_decision_sequence;
        action_event.fact_source = action_outcomes[i].contract_id;
        action_event.resource = "gold";
        action_event.value_before = action_outcomes[i].gold_before;
        action_event.value_after = action_outcomes[i].gold_after;
        action_event.delta = action_outcomes[i].gold_delta;
        if (!action_outcomes[i].affected_unit_uuids.empty())
            action_event.unit_uuid = action_outcomes[i].affected_unit_uuids.front();
        impl_->append_temporal_event(std::move(action_event));
        const auto& emitted_action_event = impl_->temporal_history.back();
        const auto action_round = impl_->round + 1;
        if (action_outcomes[i].handler_applied &&
            !action_outcomes[i].affected_unit_uuids.empty()) {
            impl_->latest_board_action_event_ids[i] = emitted_action_event.event_id;
            impl_->latest_board_action_sequences[i] = action_outcomes[i].source_player_decision_sequence;
            impl_->latest_board_action_rounds[i] = action_round;
        }
        if (action_outcomes[i].handler_applied &&
            (action_outcomes[i].gold_delta != 0 ||
             action_outcomes[i].xp_after != action_outcomes[i].xp_before ||
             action_outcomes[i].level_after != action_outcomes[i].level_before)) {
            impl_->latest_economic_action_event_ids[i] = emitted_action_event.event_id;
            impl_->latest_economic_action_sequences[i] = action_outcomes[i].source_player_decision_sequence;
            impl_->latest_economic_action_rounds[i] = action_round;
        }
        if (action_outcomes[i].handler_applied) {
        for (const auto& uuid : action_outcomes[i].affected_unit_uuids) {
            TemporalEvent unit_event;
            unit_event.event_type = "unit_transition";
            unit_event.scope = "player";
            unit_event.player_id = static_cast<std::int32_t>(i);
            unit_event.round = action_round;
            unit_event.stage = impl_->stage;
            unit_event.causal_event_id = action_outcomes[i].event_id;
            unit_event.source_player_decision_sequence = action_outcomes[i].source_player_decision_sequence;
            unit_event.observed_player_decision_sequence = action_outcomes[i].outcome_player_decision_sequence;
            unit_event.fact_source = "TFTEngine::PlayerEnv::step";
            unit_event.transition_kind = action_outcomes[i].action_family;
            unit_event.unit_uuid = uuid;
            impl_->append_temporal_event(std::move(unit_event));
        }
        if (!action_outcomes[i].item_action_kind.empty()) {
            TemporalEvent item_event;
            item_event.event_type = "item_transition";
            item_event.scope = "player";
            item_event.player_id = static_cast<std::int32_t>(i);
            item_event.round = action_round;
            item_event.stage = impl_->stage;
            item_event.causal_event_id = action_outcomes[i].event_id;
            item_event.source_player_decision_sequence = action_outcomes[i].source_player_decision_sequence;
            item_event.observed_player_decision_sequence = action_outcomes[i].outcome_player_decision_sequence;
            item_event.fact_source = "ItemEngine";
            item_event.transition_kind = action_outcomes[i].item_action_kind;
            item_event.resource = action_outcomes[i].item_id;
            if (!action_outcomes[i].affected_unit_uuids.empty())
                item_event.unit_uuid = action_outcomes[i].affected_unit_uuids.front();
            impl_->append_temporal_event(std::move(item_event));
        }
        }
        const auto append_resource_transition = [&](const std::string& resource,
            std::int64_t before, std::int64_t after) {
            if (before == after) return;
            TemporalEvent resource_event;
            resource_event.event_type = "resource_transition";
            resource_event.scope = "player";
            resource_event.player_id = static_cast<std::int32_t>(i);
            resource_event.round = action_round;
            resource_event.stage = impl_->stage;
            resource_event.causal_event_id = action_outcomes[i].event_id;
            resource_event.source_player_decision_sequence = action_outcomes[i].source_player_decision_sequence;
            resource_event.observed_player_decision_sequence = action_outcomes[i].outcome_player_decision_sequence;
            resource_event.fact_source = "TFTEngine::PlayerEnv::step";
            resource_event.resource = resource;
            resource_event.value_before = before;
            resource_event.value_after = after;
            resource_event.delta = after - before;
            impl_->append_temporal_event(std::move(resource_event));
        };
        if (action_outcomes[i].handler_applied) {
            append_resource_transition("gold", action_outcomes[i].gold_before, action_outcomes[i].gold_after);
            append_resource_transition("xp", action_outcomes[i].xp_before, action_outcomes[i].xp_after);
            append_resource_transition("level", action_outcomes[i].level_before, action_outcomes[i].level_after);
        }
        if (!transition.acted) {
            continue;
        }
        const auto& item_action = impl_->player_envs[i].last_item_action;
        if (item_action.kind == "anvil_component_choice" ||
            item_action.kind == "anvil_completed_item_choice") {
            item_action_events.emplace_back(
                "ITEM_ANVIL_CHOSEN: player=" + std::to_string(i) +
                ", kind=" + item_action.kind +
                ", item=" + item_action.item_id +
                ", stage=" + std::to_string(impl_->stage));
        } else if (item_action.kind == "equip_inventory_item" ||
                   item_action.kind == "craft_and_equip") {
            item_action_events.emplace_back(
                "ITEM_ACTION_APPLIED: player=" + std::to_string(i) +
                ", kind=" + item_action.kind +
                ", item=" + item_action.item_id +
                ", target_uuid=" + item_action.target_uuid +
                ", fit=" + std::to_string(item_action.fit) +
                ", reward=" + std::to_string(item_action.assignment_reward) +
                ", stage=" + std::to_string(impl_->stage));
        }
        action_rewards[i] = transition.action_reward;
        capacity_violations[i] = transition.board_capacity_violation;
        action_costs[i] = transition.action_cost;
        sale_proceeds[i] = transition.sale_proceeds;
        gold_before_actions[i] = transition.gold_before_action;
        gold_after_actions[i] = transition.gold_after_action;
        interest_before_actions[i] = transition.interest_before_action;
        interest_after_actions[i] = transition.interest_after_action;
        level_before_actions[i] = transition.level_before_action;
        level_after_actions[i] = transition.level_after_action;
        xp_before_actions[i] = transition.xp_before_action;
        xp_after_actions[i] = transition.xp_after_action;
        round_rewards[i] += transition.action_reward;
        impl_->player_envs[i].round_reward_total = round_rewards[i];
        impl_->player_envs[i].total_reward += round_rewards[i];
        impl_->sync_player_economy(i);
        if (effective_actions[i].values[0] != 6) {
            impl_->refresh_masks(i);
        }
        if (!timer_enabled) {
            impl_->mark_round_completion(i);
        }
    }

    // ========================================================
    // RESOLUÇÃO CONDICIONAL DA RODADA
    // ========================================================

    std::vector<std::string> round_events;
    round_events.insert(round_events.end(),
                        item_action_events.begin(), item_action_events.end());
    bool round_resolved = false;

    // In viewer/runtime mode the wall-clock timer owns the preparation phase.
    // PASS does not resolve combat early; only the timer ends this phase.
    if (timer_enabled && timer_expired) {
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (impl_->player_envs[i].info.alive) {
                impl_->round_finished[i] = true;
            }
        }
    }

    const bool preparation_complete = timer_enabled
        ? timer_expired
        : impl_->all_alive_players_finished_round();

    if (preparation_complete) {
        round_resolved = true;
        impl_->last_economy_resolution_events.clear();
        impl_->last_pvp_result_credit_events.clear();

        // Primeiro resolve o PvP quando esta rodada possui combate entre
        // jogadores. PvE/carrossel não concedem bônus de vitória nem alteram
        // sequências; eles avançam a economia, mas não simulamos seus drops.
        const auto rewards_before_combat = round_rewards;
        const auto current_round_number = step_round_number;
        if (is_pvp_round(current_round_number)) {
            impl_->resolve_combats(
            round_events, round_rewards, combat_rewards, capture_audit_snapshot);
        } else {
            for (auto& player_env : impl_->player_envs) {
                player_env.info.opponent_id.reset();
            }
            round_events.emplace_back(
                "ROUND_NO_PVP: fase de abertura/PvE/carrossel; "
                "nenhum bônus PvP ou streak foi aplicado."
            );
        }

        // Resolve item-anvil rewards from the completed PvE encounter. The
        // choices are generated once from the active catalog and then selected
        // by the policy during the next preparation phase.
        impl_->grant_round_pve_item_rewards(current_round_number, round_events);

        // A renda/XP calculada é para a próxima preparação; o estado começa
        // em round=0 (1-1), então a próxima rodada é current_round_number + 1.
        const auto next_round_number =
            static_cast<std::int32_t>(current_round_number + 1);

        if (!impl_->done && impl_->alive_players > 1) {
            for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
                auto& player_env = impl_->player_envs[i];
                if (!player_env.info.alive || player_env.info.hp <= 0.0f) {
                    continue;
                }

                const auto economy_result = impl_->economy_engine.resolve_round(
                    player_env.economy,
                    next_round_number
                );
                AuditEconomyResolutionEvent economy_event{};
                economy_event.player_id = static_cast<std::int32_t>(i);
                economy_event.resolved_after_round = current_round_number;
                economy_event.income_for_round = economy_result.round;
                economy_event.old_gold = economy_result.old_gold;
                economy_event.gold_before_interest = economy_result.gold_before_interest;
                economy_event.gold_before_income = economy_result.gold_before_income;
                economy_event.new_gold = economy_result.new_gold;
                economy_event.base_gold = economy_result.base_gold;
                economy_event.interest_gold = economy_result.interest_gold;
                economy_event.streak_gold = economy_result.streak_gold;
                economy_event.win_gold = economy_result.win_gold;
                economy_event.total_gold = economy_result.total_gold;
                economy_event.old_level = economy_result.old_level;
                economy_event.new_level = economy_result.new_level;
                economy_event.leveled_up = economy_result.leveled_up;
                economy_event.xp = economy_result.xp;
                economy_event.xp_to_next = economy_result.xp_to_next;
                impl_->last_economy_resolution_events.push_back(std::move(economy_event));
                impl_->sync_player_economy(i);

                // A loja é renovada para o próximo turno após atualizar o nível.
                player_env.shop->roll(player_env.economy.level);
            }
        }

        // TFTLobby aplica a recompensa de colocação uma única vez assim que
        // a posição do jogador é conhecida (inclusive para eliminados).
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (impl_->player_envs[i].placement_reward_given ||
                !impl_->player_envs[i].info.placement.has_value()) {
                continue;
            }
            const auto placement = *impl_->player_envs[i].info.placement;
            if (placement < 1 ||
                placement > static_cast<std::int32_t>(kPlayersPerLobby)) {
                throw std::logic_error("Colocacao invalida ao calcular recompensa terminal.");
            }
            const double placement_reward =
                reward_model::placement(placement, static_cast<int>(kPlayersPerLobby));
            placement_rewards[i] = static_cast<float>(placement_reward);
            round_rewards[i] += placement_rewards[i];
            impl_->player_envs[i].placement_reward_given = true;
            round_events.emplace_back(
                "PLACEMENT_REWARD: jogador " + std::to_string(i) +
                ", colocacao=" + std::to_string(placement) +
                ", recompensa=" + std::to_string(placement_reward));
        }

        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            // Python clamps the per-player action transition inside env.step(),
            // then TFTLobby adds combat and placement rewards without clamping
            // that combined value a second time.
            impl_->player_envs[i].round_reward_total = round_rewards[i];
            impl_->player_envs[i].total_reward += round_rewards[i] - rewards_before_combat[i];
        }

        // O bônus de vitória já foi creditado no ouro pelo combate.
        // Limpa apenas o acumulador do relatório desta rodada.
        for (auto& player_env : impl_->player_envs) {
            player_env.economy.round_win_gold = 0;
        }

        // A lobby Python só avança se ainda houver pelo menos dois
        // jogadores vivos. A partida encerrada mantém a rodada final.
        if (!impl_->done && impl_->alive_players > 1) {
            ++impl_->round;

            const std::uint32_t public_round = impl_->round + 1;
            impl_->stage = stage_for_round(public_round);

            // Start a fresh anti-loop local history for the new preparation,
            // while retaining only signatures from the previous four rounds.
            for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
                auto& player_env = impl_->player_envs[i];
                player_env.anti_loop.begin_round(public_round);
                if (player_env.info.alive) {
                    impl_->register_position_state(i);
                    // The old-round masks were generated before begin_round;
                    // rebuild them now so the first next-round action sees the
                    // cleared local history and the fresh visited-state window.
                }
            }
            impl_->reset_round_completion();
        }

        // Publish strategic context only after the public decision round/stage
        // has reached its final boundary. refresh_native_strategic_state()
        // derives its identity from round + 1 and stage_for_round(round + 1);
        // calling it before the increment attached completed-round evidence to
        // the next PPO observation and made target-level evidence stale.
        // Terminal lobbies do not advance, so the same call naturally retains
        // the final round/stage rather than fabricating a next-round context.
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            if (impl_->player_envs[i].info.alive) {
                impl_->refresh_native_strategic_state(i);
            }
        }

        // All combat, PvE reward, economy, shop and AntiLoop mutations for the
        // resolved round are complete. Publish one coherent mask generation.
        for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
            impl_->refresh_masks(i);
        }
    }

    // Publish delayed factual consequences only after their native producers
    // have completed. They point to the latest same-round action for the affected
    // player; they never become PPO labels or inferred future predictions.
    const auto append_delayed_fact = [&](const std::string& type, std::int32_t player_id,
        const std::string& fact_source, const std::string& unit_uuid,
        const std::string& related_uuid, const std::string& resource,
        std::int64_t before, std::int64_t after, bool economic_cause = false) {
        TemporalEvent event;
        event.event_type = type;
        const bool has_player_owner = player_id >= 0 &&
            static_cast<std::size_t>(player_id) < kPlayersPerLobby;
        event.scope = has_player_owner ? "player" : "lobby";
        event.player_id = has_player_owner ? player_id : -1;
        event.round = (round_resolved && impl_->round > 0) ? impl_->round : impl_->round + 1;
        event.stage = impl_->stage;
        event.fact_source = fact_source;
        event.unit_uuid = unit_uuid;
        event.related_unit_uuid = related_uuid;
        event.resource = resource;
        event.value_before = before;
        event.value_after = after;
        event.delta = after - before;
        event.delayed = true;
        if (player_id >= 0 && static_cast<std::size_t>(player_id) < kPlayersPerLobby) {
            const auto p = static_cast<std::size_t>(player_id);
            const auto consequence_round = (round_resolved && impl_->round > 0)
                ? impl_->round : impl_->round + 1;
            const auto& causal_id = economic_cause
                ? impl_->latest_economic_action_event_ids[p]
                : impl_->latest_board_action_event_ids[p];
            const auto causal_round = economic_cause
                ? impl_->latest_economic_action_rounds[p]
                : impl_->latest_board_action_rounds[p];
            const auto causal_sequence = economic_cause
                ? impl_->latest_economic_action_sequences[p]
                : impl_->latest_board_action_sequences[p];
            if (causal_round == consequence_round && !causal_id.empty()) {
                event.causal_event_id = causal_id;
                event.source_player_decision_sequence = causal_sequence;
            }
            event.observed_player_decision_sequence = impl_->player_decision_sequences[p] + 1;
        }
        impl_->append_temporal_event(std::move(event));
    };
    if (round_resolved) {
    for (const auto& event : impl_->last_combat_damage_events) {
        append_delayed_fact("combat_damage", event.target_player_id, "CombatEngine",
            event.target_unit_uuid, event.source_unit_uuid, "health", 0,
            -static_cast<std::int64_t>(std::llround(event.final_damage)));
    }
    for (const auto& event : impl_->last_combat_attack_events) {
        append_delayed_fact("combat_attack", event.source_player_id, "CombatEngine",
            event.source_unit_uuid, event.target_unit_uuid, "damage", 0,
            static_cast<std::int64_t>(std::llround(event.damage)));
    }
    for (const auto& event : impl_->last_combat_death_events) {
        append_delayed_fact("combat_death", event.unit_player_id, "CombatEngine",
            event.unit_uuid, event.killer_unit_uuid, "unit_alive", 1, 0);
    }
    for (const auto& event : impl_->last_economy_resolution_events) {
        append_delayed_fact("economy_resolution", event.player_id, event.producer,
            {}, {}, "gold", event.old_gold, event.new_gold, true);
        if (event.old_level != event.new_level)
            append_delayed_fact("level_transition", event.player_id, event.producer,
                {}, {}, "level", event.old_level, event.new_level, true);
    }
    for (const auto& event : impl_->last_pvp_result_credit_events) {
        append_delayed_fact("pvp_result_credit", event.winner_player_id, event.producer,
            {}, {}, "gold", event.gold_before_credit, event.gold_after_credit, true);
    }
    for (std::size_t player = 0; player < kPlayersPerLobby; ++player) {
        const auto hp_after = impl_->player_envs[player].info.hp;
        if (std::abs(hp_after - hp_before_step[player]) > 0.001f) {
            append_delayed_fact("player_health_transition", static_cast<std::int32_t>(player),
                "TFTEngine::resolve_combats", {}, {}, "hp",
                static_cast<std::int64_t>(std::llround(hp_before_step[player])),
                static_cast<std::int64_t>(std::llround(hp_after)));
        }
        if (alive_before_step[player] && !impl_->player_envs[player].info.alive) {
            append_delayed_fact("player_elimination", static_cast<std::int32_t>(player),
                "TFTEngine::resolve_combats", {}, {}, "alive", 1, 0);
            impl_->player_envs[player].anti_loop.reset();
            impl_->latest_board_action_event_ids[player].clear();
            impl_->latest_economic_action_event_ids[player].clear();
            impl_->latest_board_action_sequences[player] = 0;
            impl_->latest_economic_action_sequences[player] = 0;
            impl_->latest_board_action_rounds[player] = 0;
            impl_->latest_economic_action_rounds[player] = 0;
        }
    }
        const auto resolved_round = (impl_->round > 0) ? impl_->round : impl_->round + 1;
        for (std::size_t player = 0; player < kPlayersPerLobby; ++player) {
            const auto active = impl_->composition_intelligence_players[player].active.current();
            const std::string composition_after = active ? active->candidate.composition_id : std::string{};
            const std::uint64_t composition_version_after = active ? active->version : 0;
            if (composition_before_step[player] != composition_after ||
                composition_version_before_step[player] != composition_version_after) {
                TemporalEvent composition_event;
                composition_event.event_type = "composition_transition";
                composition_event.scope = "player";
                composition_event.player_id = static_cast<std::int32_t>(player);
                composition_event.round = resolved_round;
                composition_event.stage = impl_->stage;
                composition_event.fact_source = "ActiveCompositionManager";
                composition_event.transition_kind = "active_composition";
                composition_event.identity_before = composition_before_step[player];
                composition_event.identity_after = composition_after;
                composition_event.value_before = static_cast<std::int64_t>(composition_version_before_step[player]);
                composition_event.value_after = static_cast<std::int64_t>(composition_version_after);
                composition_event.delayed = true;
                if (impl_->latest_board_action_rounds[player] == resolved_round &&
                    !impl_->latest_board_action_event_ids[player].empty()) {
                    composition_event.causal_event_id = impl_->latest_board_action_event_ids[player];
                    composition_event.source_player_decision_sequence = impl_->latest_board_action_sequences[player];
                    composition_event.observed_player_decision_sequence = impl_->player_decision_sequences[player] + 1;
                }
                impl_->append_temporal_event(std::move(composition_event));
            }
        }
        TemporalEvent event;
        event.event_type = "round_transition";
        event.scope = "lobby";
        event.player_id = -1;
        event.round = impl_->round + 1;
        event.stage = impl_->stage;
        event.fact_source = "TFTEngine::step";
        event.delayed = true;
        impl_->append_temporal_event(std::move(event));
    }

    // ========================================================
    // RESULTADO
    // ========================================================

    StepResult result{};

    result.observations = impl_->build_observations();
    result.observation_dim = impl_->observation_dim();

    result.rewards = round_rewards;
    result.action_rewards = action_rewards;
    result.combat_rewards = combat_rewards;
    result.placement_rewards = placement_rewards;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        result.dones[i] = (!impl_->player_envs[i].info.alive || impl_->done) ? 1 : 0;
    }

    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) result.action_masks[i] = impl_->player_envs[i].action_masks;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) result.players[i] = impl_->player_envs[i].info;
    result.action_traces = action_traces;
    result.action_outcome_events = action_outcomes;

    result.lobby_done = impl_->done;
    result.engine_instance_id = impl_->engine_instance_id;
    result.episode_id = impl_->episode_id;
    if (impl_->decision_sequence == std::numeric_limits<std::uint64_t>::max()) {
        throw std::overflow_error("Sequencia de decisao da Engine esgotada.");
    }
    result.decision_sequence = ++impl_->decision_sequence;
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        if (impl_->player_decision_sequences[i] == std::numeric_limits<std::uint64_t>::max()) {
            throw std::overflow_error("Sequencia de decisao do jogador esgotada.");
        }
        result.player_decision_sequences[i] = ++impl_->player_decision_sequences[i];
    }
    result.round = impl_->round + 1;
    result.combat_reward_round = step_round_number;
    result.stage = impl_->stage;
    result.alive_players = impl_->alive_players;
    if (impl_->audit_snapshot_generation == std::numeric_limits<std::uint64_t>::max())
        throw std::overflow_error("Decision profile batch generation exhausted.");
    const auto profile_batch_id = ++impl_->audit_snapshot_generation;
    auto decision_state = std::make_shared<NativeDecisionState>();
    decision_state->semantic_projection = capture_semantic_projection(profile_batch_id);
    decision_state->action_masks = result.action_masks;
    if (capture_audit_snapshot) {
        decision_state->audit_snapshot = std::make_shared<AuditSnapshot>(
            this->capture_audit_snapshot(profile_batch_id));
    }
    result.native_decision_state = std::move(decision_state);
    result.temporal_history_complete = !impl_->temporal_history_truncated;
    for (const auto& event : impl_->temporal_history) {
        if (event.global_sequence > temporal_sequence_before_step)
            result.temporal_events.push_back(event);
    }

    result.events.emplace_back(
        "Acoes de loja, economia, venda e movimentacao "
        "executadas pelo TFTEngine."
    );
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        result.events.emplace_back(
            "ECONOMIC_ACTION player " + std::to_string(i) +
            " action_cost=" + std::to_string(action_costs[i]) +
            " sale_proceeds=" + std::to_string(sale_proceeds[i]) +
            " gold_before=" + std::to_string(gold_before_actions[i]) +
            " gold_after=" + std::to_string(gold_after_actions[i]) +
            " interest_before=" + std::to_string(interest_before_actions[i]) +
            " interest_after=" + std::to_string(interest_after_actions[i]) +
            " level_before=" + std::to_string(level_before_actions[i]) +
            " level_after=" + std::to_string(level_after_actions[i]) +
            " xp_before=" + std::to_string(xp_before_actions[i]) +
            " xp_after=" + std::to_string(xp_after_actions[i])
        );
        if (capacity_violations[i]) {
            result.events.emplace_back(
                "RULE_VIOLATION: jogador " + std::to_string(i) +
                " tentou exceder a capacidade do nivel; movimento recusado."
            );
        }
    }

    if (!round_resolved) {
        result.events.emplace_back(
            "ROUND_WAITING: fase de preparacao ainda ativa; "
            "aguardando o temporizador ou PASS de todos os jogadores vivos."
        );
    } else {
        result.events.emplace_back("ROUND_RESOLVED");
    }
    result.events.insert(
        result.events.end(),
        round_events.begin(),
        round_events.end()
    );
    result.events.insert(
        result.events.end(),
        impl_->pending_combat_prediction_events.begin(),
        impl_->pending_combat_prediction_events.end()
    );
    impl_->pending_combat_prediction_events.clear();

    return result;
}

// ============================================================
// MÁSCARAS DE AÇÃO
// ============================================================

std::array<PlayerActionMasks, kPlayersPerLobby>
TFTEngine::get_action_masks() const {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    std::array<PlayerActionMasks, kPlayersPerLobby> result{};
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) result[i] = impl_->player_envs[i].action_masks;
    return result;
}

std::vector<std::pair<std::int32_t, std::string>>
TFTEngine::get_champion_api_name_map() const {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();

    std::vector<std::pair<std::int32_t, std::string>> result;
    result.reserve(impl_->catalog->size());
    for (const auto& champion : impl_->catalog->all()) {
        if (champion.internal_id < 0 || champion.api_name.empty()) continue;
        result.emplace_back(champion.internal_id, champion.api_name);
    }
    return result;
}

std::string TFTEngine::adapt_opgg_compositions_json(const std::string& catalog_json) const {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();

    const auto input = nlohmann::json::parse(catalog_json);
    const auto adapted = composition_intelligence::OppgCompositionAdapter::adapt(
        input, impl_->catalog->all());
    nlohmann::json output;
    output["ok"] = adapted.ok();
    output["diagnostics"] = adapted.diagnostics;
    output["candidates"] = nlohmann::json::array();
    for (const auto& candidate : adapted.candidates) {
        nlohmann::json units = nlohmann::json::array();
        for (const auto& unit : candidate.units) {
            units.push_back({
                {"champion_id", unit.champion_id},
                {"role", static_cast<int>(unit.role)},
                {"core", unit.core},
                {"priority", unit.priority}
            });
        }
        output["candidates"].push_back({
            {"composition_id", candidate.composition_id},
            {"source", "opgg"},
            {"set_id", candidate.set_id},
            {"patch", candidate.patch},
            {"source_score", candidate.source_score},
            {"source_reference", candidate.source_reference},
            {"units", std::move(units)},
            {"main_carry_id", candidate.main_carry_id},
            {"target_board_size", candidate.target_board_size}
        });
    }
    return output.dump();
}


bool TFTEngine::has_strategic_audit_sidecar() const noexcept {
    return impl_ && !impl_->strategic_audit_path.empty();
}

void TFTEngine::set_strategic_direction_pivot_audit_path(const std::string& path) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    impl_->strategic_audit_path = path;
    impl_->strategic_external_active_identity.fill(std::string{});
    impl_->strategic_external_active_version.fill(0);
    if (!path.empty() && path.rfind("memory://", 0) != 0) {
        std::error_code remove_error;
        std::filesystem::remove(path, remove_error);
    }
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        impl_->strategic_runtimes[i] =
            std::make_unique<strategy::UnifiedStrategicRuntime>(
                impl_->composition_intelligence_players[i].active,
                impl_->strategic_planner_commitments[i], path);
    }
}

bool TFTEngine::publish_combat_prediction_evidence(
    const combat_evidence::SurvivalRiskEvidence& evidence) {
    if (!impl_) return false;
    impl_->ensure_open();
    if (!evidence.available || evidence.player_id < 0 ||
        evidence.player_id >= static_cast<std::int32_t>(kPlayersPerLobby))
        return false;
    const auto player_id = static_cast<std::size_t>(evidence.player_id);
    if (!impl_->player_envs[player_id].info.alive ||
        evidence.match_id != impl_->episode_id ||
        evidence.round != impl_->round + 1 ||
        impl_->strategic_context_sequences[player_id] ==
            std::numeric_limits<std::uint64_t>::max() ||
        evidence.sequence != impl_->strategic_context_sequences[player_id] + 1)
        return false;

    strategy::StrategicSharedContext validation_context;
    validation_context.match_id = impl_->episode_id;
    validation_context.player_id = evidence.player_id;
    validation_context.round = impl_->round + 1;
    validation_context.sequence = evidence.sequence;
    if (!combat_evidence::apply_to_economic_context(evidence, validation_context))
        return false;

    impl_->pending_combat_prediction_evidence[player_id] = evidence;
    return true;
}

std::vector<std::string> TFTEngine::get_composition_diagnostics_jsonl() const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    std::vector<nlohmann::json> ordered;
    for (const auto& player : impl_->composition_intelligence_players)
        for (const auto& snapshot : player.snapshots) ordered.push_back(snapshot);
    std::stable_sort(ordered.begin(), ordered.end(), [](const auto& left, const auto& right) {
        return left.value("sequence", std::uint64_t{0}) < right.value("sequence", std::uint64_t{0});
    });
    std::vector<std::string> result;
    result.reserve(ordered.size());
    for (const auto& snapshot : ordered) result.push_back(snapshot.dump());
    return result;
}

void TFTEngine::clear_composition_diagnostics() {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    for (auto& player : impl_->composition_intelligence_players)
        player.snapshots.clear();
}

std::vector<std::string> TFTEngine::get_strategic_direction_pivot_audit_records() const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    std::vector<std::string> result;
    for (const auto& runtime : impl_->strategic_runtimes) {
        if (!runtime) continue;
        auto records = runtime->get_audit_records();
        result.insert(result.end(), records.begin(), records.end());
    }
    return result;
}

void TFTEngine::clear_strategic_direction_pivot_audit_records() {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    for (auto& runtime : impl_->strategic_runtimes)
        if (runtime) runtime->clear_audit_records();
}

std::vector<std::string> TFTEngine::drain_strategic_direction_pivot_audit_records() {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    std::vector<std::string> result;
    for (auto& runtime : impl_->strategic_runtimes) {
        if (!runtime) continue;
        auto records = runtime->drain_audit_records();
        result.insert(result.end(),
            std::make_move_iterator(records.begin()),
            std::make_move_iterator(records.end()));
    }
    return result;
}

SemanticProjectionCarrier TFTEngine::get_semantic_projection() const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (impl_->audit_snapshot_generation == std::numeric_limits<std::uint64_t>::max())
        throw std::overflow_error("Semantic projection generation exhausted.");
    return capture_semantic_projection(++impl_->audit_snapshot_generation);
}

SemanticProjectionCarrier TFTEngine::capture_semantic_projection(
    std::uint64_t profile_batch_id
) const {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    if (profile_batch_id == 0)
        throw std::invalid_argument("Semantic profile batch ID must be non-zero.");

    SemanticProjectionCarrier projection{};
    projection.engine_instance_id = impl_->engine_instance_id;
    projection.episode_id = impl_->episode_id;
    projection.snapshot_sequence = impl_->decision_sequence;
    projection.player_decision_sequences = impl_->player_decision_sequences;
    projection.round = impl_->round + 1;
    projection.stage = impl_->stage;

    // The semantic path owns its own projection. It does not construct or
    // traverse AuditSnapshot, temporal history, combat events, pool diagnostics,
    // anti-loop history, or audit-only item retirement records.
    const auto describe_unit = [this](
        const UnitInstance* unit, bool on_board, std::size_t slot
    ) {
        AuditUnitSnapshot result{};
        if (!unit) return result;
        result.occupied = true;
        result.champion_internal_id = unit->champion_internal_id;
        result.champion_id = unit->champion_id;
        result.uuid = unit->uuid;
        result.star = unit->star;
        const auto* definition = impl_->catalog->find_by_id(unit->champion_internal_id);
        result.cost = definition ? definition->cost : 0;
        if (definition) {
            result.trait_names = definition->traits;
            result.role = std::clamp(native_observation_role(*unit, *definition), 0, 4);
            const auto& stats = definition->stats;
            const auto& combat = definition->combat_profile;
            result.attack_damage = combat.attack_damage > 0.0
                ? combat.attack_damage : stats.attack_damage;
            result.attack_speed = combat.attack_speed > 0.0
                ? combat.attack_speed : stats.attack_speed;
            result.attack_range = combat.attack_range > 0.0
                ? combat.attack_range : stats.attack_range;
            result.max_health = combat.max_hp > 0.0
                ? combat.max_hp : stats.max_hp;
            result.armor = stats.armor;
            result.magic_resist = stats.magic_resist;
        }
        result.item_ids.reserve(unit->items.size());
        for (const auto& item : unit->items) result.item_ids.push_back(item.api_name);
        (void)on_board;
        (void)slot;
        return result;
    };

    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        const auto& source = impl_->player_envs[i];
        auto& target = projection.players[i];
        auto& strategic = target.strategic_state;

        target.player_id = static_cast<std::int32_t>(i);
        target.hp = source.info.hp;
        target.damage_taken = source.info.damage_taken;
        target.alive = source.info.alive;
        target.wins = source.info.wins;
        target.losses = source.info.losses;
        target.placement = source.info.placement;
        target.opponent_id = source.info.opponent_id;
        target.gold = source.economy.gold;
        target.level = source.economy.level;
        target.xp = source.economy.xp;
        target.win_streak = source.economy.win_streak;
        target.loss_streak = source.economy.loss_streak;
        target.gold_before_interest = source.economy.gold_before_interest;
        target.interest_if_resolved_now =
            impl_->economy_engine.get_interest(source.economy.gold);

        // Keep the same live board evaluation used by the audit projection.
        const auto board_eval = impl_->board_evaluation(i);
        target.board_quality_score = board_eval.total_score;
        target.board_positional_score = board_eval.positional_score;
        target.board_structural_score = board_eval.structural_score;
        target.board_exposed_carries = board_eval.exposed_carry_count;
        target.board_frontline_count = board_eval.frontline_count;
        target.board_isolated_frontline_count = board_eval.isolated_frontline_count;
        target.board_important_bench_units_unplayed =
            board_eval.important_bench_units_unplayed;
        target.board_frontline_lane_count = board_eval.frontline_lane_count;
        target.board_exposed_main_carries = board_eval.exposed_main_carry_count;
        target.board_fragile_frontline_count = board_eval.fragile_frontline_count;
        target.board_missing_frontline_count = board_eval.missing_frontline_count;
        target.board_missing_backline_count = board_eval.missing_backline_count;
        target.board_active_trait_count = board_eval.active_trait_count;
        target.board_strategic_fit_score = board_eval.strategic_fit_score;
        target.board_unit_quality_score = board_eval.unit_quality_score;
        target.board_trait_coherence_score = board_eval.trait_coherence_score;
        target.actions_taken_this_round = source.actions_taken_this_round;
        target.board_move_age = source.board_move_age;

        strategic.episode_id = impl_->episode_id;
        strategic.player_decision_sequence = impl_->player_decision_sequences[i];
        strategic.strategic_context_sequence = impl_->strategic_context_sequences[i];
        strategic.strategic_refresh_failed =
            !impl_->strategic_refresh_failure_reasons[i].empty();
        strategic.strategic_refresh_failure_reason =
            impl_->strategic_refresh_failure_reasons[i];
        const auto& planner_runtime = impl_->composition_intelligence_players[i];
        strategic.composition_candidate_set_json =
            planner_runtime.composition_candidate_set_json_for(
                impl_->episode_id, static_cast<std::int32_t>(i),
                projection.round, impl_->strategic_context_sequences[i]);
        strategic.planner_outputs_valid = planner_runtime.planner_outputs_valid;
        strategic.planner_output_sequence = planner_runtime.lineup.sequence;
        strategic.opportunity_costs = impl_->strategic_opportunity_costs[i];
        strategic.opportunity_cost_available = !strategic.opportunity_costs.empty();

        if (planner_runtime.planner_outputs_valid) {
            for (const auto& priority : planner_runtime.unit_priorities.units) {
                strategic.unit_priorities.push_back({
                    priority.champion_id,
                    static_cast<std::int32_t>(priority.intent),
                    static_cast<std::int32_t>(priority.relation),
                    priority.priority,
                    priority.target_star,
                    priority.sale_restricted,
                    std::isfinite(priority.confidence)
                        ? std::clamp(priority.confidence, 0.0, 1.0) : 0.0
                });
            }
            for (const auto& slot : planner_runtime.lineup.selected_board)
                strategic.lineup_selected_unit_ids.push_back(slot.champion_id);
            strategic.lineup_entry_unit_ids = planner_runtime.lineup.entries;
            strategic.lineup_exit_unit_ids = planner_runtime.lineup.exits;
            strategic.lineup_deferred_unit_ids =
                planner_runtime.lineup.deferred_target_ids;
        }
        strategic.player_id = static_cast<std::int32_t>(i);
        strategic.round = projection.round;

        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>> owned_by_star;
        const auto count_owned_copy = [&owned_by_star](
            const std::optional<UnitInstance>& unit
        ) {
            if (!unit) return;
            const auto star = static_cast<std::size_t>(std::clamp(unit->star, 1, 3));
            ++owned_by_star[unit->champion_internal_id][star];
        };
        for (const auto& unit : source.board) count_owned_copy(unit);
        for (const auto& unit : source.bench) count_owned_copy(unit);
        std::vector<std::int32_t> copy_progress_ids;
        copy_progress_ids.reserve(owned_by_star.size());
        for (const auto& [champion_id, _] : owned_by_star)
            copy_progress_ids.push_back(champion_id);
        std::sort(copy_progress_ids.begin(), copy_progress_ids.end());
        for (const auto champion_id : copy_progress_ids) {
            const auto& counts = owned_by_star.at(champion_id);
            std::int32_t highest_star = 3;
            while (highest_star > 0 &&
                   counts[static_cast<std::size_t>(highest_star)] == 0)
                --highest_star;
            strategic.unit_copy_progress.push_back(AuditUnitCopyProgressSnapshot{
                champion_id,
                strategy::owned_star_equivalent_copies(counts),
                strategy::copies_toward_next_star(counts, highest_star),
                highest_star
            });
        }

        const auto active_composition =
            impl_->composition_intelligence_players[i].active.current();
        if (active_composition && active_composition->version > 0 &&
            !active_composition->candidate.composition_id.empty()) {
            const auto& candidate = active_composition->candidate;
            strategic.active_composition_valid = true;
            strategic.active_composition_id = candidate.composition_id;
            strategic.active_composition_version = active_composition->version;
            for (const auto& unit : candidate.units) {
                strategic.active_unit_ids.push_back(unit.champion_id);
                if (unit.core)
                    strategic.active_core_unit_ids.push_back(unit.champion_id);
            }
        }

        const auto& target_level_plan = planner_runtime.target_level_plan;
        CompositionTargetLevelEvidenceSnapshot target_level_evidence_snapshot;
        const auto& target_evidence = target_level_plan.evidence;
        if (target_evidence.round) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Round;
            target_level_evidence_snapshot.round = *target_evidence.round;
        }
        if (target_evidence.stage) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Stage;
            target_level_evidence_snapshot.stage = *target_evidence.stage;
        }
        if (target_evidence.current_level) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::CurrentLevel;
            target_level_evidence_snapshot.current_level = *target_evidence.current_level;
        }
        if (target_evidence.gold) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Gold;
            target_level_evidence_snapshot.gold = *target_evidence.gold;
        }
        if (target_evidence.hp) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Hp;
            target_level_evidence_snapshot.hp = *target_evidence.hp;
        }
        if (target_evidence.board_strength) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::BoardStrength;
            target_level_evidence_snapshot.board_strength = *target_evidence.board_strength;
        }
        if (target_evidence.main_carry_cost) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::MainCarryCost;
            target_level_evidence_snapshot.main_carry_cost = *target_evidence.main_carry_cost;
        }
        if (target_evidence.main_carry_available) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::MainCarryAvailability;
            target_level_evidence_snapshot.main_carry_available =
                *target_evidence.main_carry_available;
        }
        if (target_evidence.available_target_units) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::AvailableTargetUnits;
            target_level_evidence_snapshot.available_target_units =
                *target_evidence.available_target_units;
        }
        if (target_evidence.target_unit_count) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::TargetUnitCount;
            target_level_evidence_snapshot.target_unit_count = *target_evidence.target_unit_count;
        }
        if (target_evidence.target_unit_cost_total) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::TargetUnitCostTotal;
            target_level_evidence_snapshot.target_unit_cost_total =
                *target_evidence.target_unit_cost_total;
        }
        strategic.composition_target_level_evidence = target_level_evidence_snapshot;

        const bool target_plan_attached = active_composition &&
            target_level_plan.composition_id == active_composition->candidate.composition_id &&
            target_level_plan.composition_version == active_composition->version;
        const bool target_plan_selected = target_plan_attached && target_level_plan.valid;
        const bool target_plan_evidence_matches_snapshot =
            target_evidence.round && *target_evidence.round == projection.round &&
            target_evidence.stage && *target_evidence.stage == projection.stage &&
            target_evidence.current_level &&
                *target_evidence.current_level == source.economy.level &&
            target_evidence.gold && *target_evidence.gold == source.economy.gold &&
            target_evidence.hp &&
                std::abs(*target_evidence.hp - static_cast<double>(source.info.hp)) <= 1e-6 &&
            target_evidence.board_strength &&
                std::abs(*target_evidence.board_strength - board_eval.total_score) <= 1e-6;
        const bool target_plan_evidence_current =
            target_plan_selected && target_level_plan.evidence_current &&
            target_plan_evidence_matches_snapshot;
        const auto assign_target_level_plan = [&](auto& carrier) {
            carrier.composition_target_level_valid = target_plan_selected;
            carrier.composition_target_level_evidence_current =
                target_plan_evidence_current;
            carrier.composition_target_level_composition_id =
                target_level_plan.composition_id;
            carrier.composition_target_level =
                target_plan_selected ? target_level_plan.target_level : 0;
            carrier.composition_target_level_previous = target_level_plan.previous_target_level;
            carrier.composition_target_level_revision_reason = target_level_plan.revision_reason;
            carrier.composition_target_level_plan_version = target_level_plan.version;
            carrier.composition_target_level_composition_version =
                target_level_plan.composition_version;
            carrier.composition_target_level_selected_round =
                target_level_plan.selected_round;
            carrier.composition_target_level_reason = target_level_plan.reason;
            carrier.composition_target_level_provenance = target_level_plan.provenance;
            carrier.composition_target_level_evidence = target_level_evidence_snapshot;
        };
        assign_target_level_plan(strategic);

        const auto& commitment = impl_->strategic_planner_commitments[i];
        if (!commitment.composition_direction.empty()) {
            strategic.direction_valid = true;
            strategic.direction_identity = commitment.composition_direction;
        }
        if (impl_->strategic_runtimes[i]) {
            const auto& anchors = impl_->strategic_runtimes[i]->machine().anchors();
            if (anchors.direction_anchor.is_valid()) {
                strategic.direction_valid = true;
                strategic.direction_identity = anchors.direction_anchor.identity;
                strategic.direction_reference_unit_ids =
                    anchors.direction_anchor.reference_unit_ids;
            }
            if (anchors.pivot_candidate.is_valid()) {
                strategic.pivot_candidate_valid = true;
                strategic.pivot_candidate_identity = anchors.pivot_candidate.identity;
                strategic.pivot_target_composition_identity =
                    anchors.pivot_candidate.target_composition_identity;
                strategic.pivot_source_composition_version =
                    anchors.pivot_candidate.source_composition_version;
                strategic.pivot_reference_unit_ids =
                    anchors.pivot_candidate.reference_unit_ids;
            }
        }

        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            target.board[slot] = describe_unit(
                source.board[slot] ? &*source.board[slot] : nullptr, true, slot);
        }
        for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
            target.bench[slot] = describe_unit(
                source.bench[slot] ? &*source.bench[slot] : nullptr, false, slot);
        }
        for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
            target.shop[slot] = describe_unit(
                source.shop->get_unit(static_cast<std::int32_t>(slot)), false, slot);
            target.shop_offer_revisions[slot] = source.shop->offer_revisions()[slot];
        }

        if (!source.item_engine) continue;
        target.item_components = source.item_engine->components();
        target.item_inventory = source.item_engine->inventory();
        for (std::size_t slot = 0; slot < source.board.size(); ++slot) {
            if (!source.board[slot] || source.board[slot]->uuid.empty()) continue;
            for (const auto& item : source.board[slot]->items)
                target.equipped_items.push_back(AuditEquippedItemSnapshot{
                    source.board[slot]->uuid, "board",
                    static_cast<std::int32_t>(slot), item.api_name});
        }
        for (std::size_t slot = 0; slot < source.bench.size(); ++slot) {
            if (!source.bench[slot] || source.bench[slot]->uuid.empty()) continue;
            for (const auto& item : source.bench[slot]->items)
                target.equipped_items.push_back(AuditEquippedItemSnapshot{
                    source.bench[slot]->uuid, "bench",
                    static_cast<std::int32_t>(slot), item.api_name});
        }
        if (impl_->item_catalog) {
            for (const auto& component : impl_->item_catalog->components)
                target.item_component_catalog.push_back(component.first);
        }
        if (const auto* pending = source.item_engine->pending_anvil()) {
            target.pending_anvil = true;
            target.pending_anvil_sequence = pending->sequence;
            target.pending_anvil_kind = static_cast<std::int32_t>(pending->kind);
            target.pending_anvil_options = pending->options;
        }

        if (!impl_->item_catalog) continue;
        const auto& item_catalog = *impl_->item_catalog;
        for (std::size_t component = 0; component < 10; ++component) {
            double count = 0.0;
            if (component < item_catalog.components.size()) {
                const auto& id = item_catalog.components[component].first;
                count = static_cast<double>(std::count(
                    source.item_engine->components().begin(),
                    source.item_engine->components().end(), id));
            }
            target.item_component_features[component] =
                static_cast<float>(std::clamp(count / 6.0, 0.0, 1.0));
        }
        for (std::size_t slot = 0; slot < 9; ++slot) {
            if (slot >= source.item_engine->inventory().size()) continue;
            if (const auto* definition =
                    source.item_engine->find(source.item_engine->inventory()[slot])) {
                target.item_inventory_features[slot] =
                    encode_item_semantic_features(*definition);
            }
        }
        target.item_recipe_features = impl_->recipe_observation_features;

        const auto profiles = impl_->semantic_item_unit_profiles(i);
        std::unordered_map<std::string, const items::UnitProfile*> profile_by_uuid;
        profile_by_uuid.reserve(profiles.size());
        for (const auto& profile : profiles)
            profile_by_uuid.emplace(profile.uuid, &profile);
        std::array<const items::UnitProfile*, kBoardSlots + kBenchSlots>
            profile_by_target{};
        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            if (!source.board[slot]) continue;
            const auto found = profile_by_uuid.find(source.board[slot]->uuid);
            if (found != profile_by_uuid.end()) profile_by_target[slot] = found->second;
        }
        for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
            if (!source.bench[slot]) continue;
            const auto found = profile_by_uuid.find(source.bench[slot]->uuid);
            if (found != profile_by_uuid.end())
                profile_by_target[kBoardSlots + slot] = found->second;
        }
        auto& fit_cache = impl_->strategic_item_fit_caches[i];
        if (!fit_cache || !fit_cache->uses(source.item_engine.get())) {
            fit_cache = std::make_unique<items::ItemFitCache>(source.item_engine.get());
        }
        for (std::size_t item_slot = 0; item_slot < 9; ++item_slot) {
            if (item_slot >= source.item_engine->inventory().size()) continue;
            const auto& item_id = source.item_engine->inventory()[item_slot];
            for (std::size_t target_slot = 0;
                 target_slot < profile_by_target.size(); ++target_slot) {
                const auto* profile = profile_by_target[target_slot];
                if (!profile) continue;
                const double fit = fit_cache->get(item_id, *profile, profile_batch_id);
                target.item_inventory_target_fit[item_slot][target_slot] =
                    static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
            }
        }

        std::array<bool, 100> recipe_available{};
        for (std::size_t first = 0; first < 10; ++first) {
            for (std::size_t second = first; second < 10; ++second) {
                bool available = false;
                if (first < item_catalog.components.size() &&
                    second < item_catalog.components.size()) {
                    available = source.item_engine->can_craft(
                        item_catalog.components[first].first,
                        item_catalog.components[second].first);
                }
                recipe_available[first * 10 + second] = available;
                recipe_available[second * 10 + first] = available;
            }
        }
        for (std::size_t recipe = 0; recipe < 100; ++recipe) {
            const auto& item_id = impl_->recipe_observation_item_ids[recipe];
            if (!recipe_available[recipe] || item_id.empty()) continue;
            for (std::size_t target_slot = 0;
                 target_slot < profile_by_target.size(); ++target_slot) {
                const auto* profile = profile_by_target[target_slot];
                if (!profile) continue;
                const double fit = fit_cache->get(item_id, *profile, profile_batch_id);
                target.item_recipe_target_fit[recipe][target_slot] =
                    static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
            }
        }

        if (const auto* pending = source.item_engine->pending_anvil()) {
            for (std::size_t option_index = 0;
                 option_index < pending->options.size() && option_index < 9;
                 ++option_index) {
                const auto& option_id = pending->options[option_index];
                auto& features = target.pending_anvil_option_features[option_index];
                double best_fit = 0.0;
                if (pending->kind == items::ItemAnvilKind::COMPONENT) {
                    const auto component = std::find_if(
                        item_catalog.components.begin(), item_catalog.components.end(),
                        [&](const auto& entry) { return entry.first == option_id; });
                    if (component != item_catalog.components.end()) {
                        const auto component_index = static_cast<std::size_t>(
                            std::distance(item_catalog.components.begin(), component));
                        if (component_index < 10) features[component_index] = 1.0f;
                    }
                    for (const auto& candidate_item : item_catalog.items) {
                        if (candidate_item.recipe_components[0] != option_id &&
                            candidate_item.recipe_components[1] != option_id) continue;
                        for (const auto& profile : profiles)
                            best_fit = std::max(best_fit,
                                fit_cache->get(candidate_item.id, profile, profile_batch_id));
                    }
                } else if (const auto* definition = source.item_engine->find(option_id)) {
                    const std::array<double, 10> stats{
                        definition->attack_damage / 100.0,
                        definition->attack_speed / 2.0,
                        definition->ability_power / 100.0,
                        definition->critical_strike_chance,
                        definition->critical_strike_damage / 2.0,
                        definition->max_health / 2000.0,
                        definition->armor / 100.0,
                        definition->magic_resist / 100.0,
                        definition->omnivamp,
                        definition->damage_amplification
                    };
                    for (std::size_t stat = 0; stat < stats.size(); ++stat)
                        features[stat] = static_cast<float>(
                            std::clamp(stats[stat], 0.0, 1.0));
                    for (const auto& profile : profiles)
                        best_fit = std::max(best_fit,
                            fit_cache->get(option_id, profile, profile_batch_id));
                }
                features[10] = static_cast<float>(
                    std::clamp(best_fit / 20.0, 0.0, 1.0));
            }
        }
    }
    return projection;
}

AuditSnapshot TFTEngine::get_audit_snapshot() const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (impl_->audit_snapshot_generation == std::numeric_limits<std::uint64_t>::max())
        throw std::overflow_error("Audit snapshot generation exhausted.");
    return capture_audit_snapshot(++impl_->audit_snapshot_generation);
}

AuditSnapshot TFTEngine::capture_audit_snapshot(
    std::uint64_t profile_batch_id
) const {
    // Audit capture remains complete, but can reuse item-profile validation
    // already performed by the semantic capture at this same decision boundary.
    SemanticProjectionCarrier* semantic_carrier = nullptr;
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    if (profile_batch_id == 0)
        throw std::invalid_argument("Audit profile batch ID must be non-zero.");

    AuditSnapshot snapshot{};
    if (semantic_carrier) {
        *semantic_carrier = SemanticProjectionCarrier{};
        semantic_carrier->engine_instance_id = impl_->engine_instance_id;
        semantic_carrier->episode_id = impl_->episode_id;
        semantic_carrier->snapshot_sequence = impl_->decision_sequence;
        semantic_carrier->player_decision_sequences = impl_->player_decision_sequences;
        semantic_carrier->round = impl_->round + 1;
        semantic_carrier->stage = impl_->stage;
    }
    snapshot.engine_instance_id = impl_->engine_instance_id;
    snapshot.episode_id = impl_->episode_id;
    snapshot.snapshot_sequence = impl_->decision_sequence;
    snapshot.player_decision_sequences = impl_->player_decision_sequences;
    snapshot.round = impl_->round + 1;
    snapshot.stage = impl_->stage;
    snapshot.finished = impl_->done;
    snapshot.temporal_history_complete = !impl_->temporal_history_truncated;
    snapshot.temporal_events = impl_->temporal_history;
    for (std::size_t player = 0; player < kPlayersPerLobby; ++player) {
        snapshot.temporal_causal_anchor_ids[player][0] = impl_->latest_board_action_event_ids[player];
        snapshot.temporal_causal_anchor_ids[player][1] = impl_->latest_economic_action_event_ids[player];
    }
    snapshot.combat_sequence = impl_->combat_sequence;
    snapshot.combat_damage_events_truncated = impl_->combat_damage_events_truncated;
    snapshot.combat_damage_events = impl_->last_combat_damage_events;
    snapshot.combat_attack_events_truncated = impl_->combat_attack_events_truncated;
    snapshot.combat_attack_events = impl_->last_combat_attack_events;
    snapshot.combat_death_events_truncated = impl_->combat_death_events_truncated;
    snapshot.combat_death_events = impl_->last_combat_death_events;
    snapshot.economy_resolution_events = impl_->last_economy_resolution_events;
    snapshot.pvp_result_credit_events = impl_->last_pvp_result_credit_events;
    auto& pool_snapshot = snapshot.shared_pool;
    pool_snapshot.total_available = impl_->pool->total_available();
    pool_snapshot.champions.reserve(impl_->catalog->size());
    for (const auto& champion : impl_->catalog->all()) {
        pool_snapshot.champions.push_back(AuditPoolChampionCount{
            champion.internal_id, champion.api_name, champion.cost,
            impl_->pool->initial_count(champion.internal_id),
            impl_->pool->available(champion.internal_id)
        });
    }
    pool_snapshot.catalog_fingerprint = impl_->champion_catalog_fingerprint;

    const auto describe_unit = [this](
        const UnitInstance* unit, bool on_board, std::size_t slot
    ) {
        AuditUnitSnapshot result{};
        if (!unit) return result;
        result.occupied = true;
        result.champion_internal_id = unit->champion_internal_id;
        result.champion_id = unit->champion_id;
        result.uuid = unit->uuid;
        result.star = unit->star;
        const auto* definition = impl_->catalog->find_by_id(
            unit->champion_internal_id
        );
        result.cost = definition ? definition->cost : 0;
        if (definition) {
            result.trait_names = definition->traits;
            result.role = std::clamp(native_observation_role(*unit, *definition), 0, 4);
            const auto& stats = definition->stats;
            const auto& combat = definition->combat_profile;
            result.attack_damage = combat.attack_damage > 0.0
                ? combat.attack_damage : stats.attack_damage;
            result.attack_speed = combat.attack_speed > 0.0
                ? combat.attack_speed : stats.attack_speed;
            result.attack_range = combat.attack_range > 0.0
                ? combat.attack_range : stats.attack_range;
            result.max_health = combat.max_hp > 0.0
                ? combat.max_hp : stats.max_hp;
            result.armor = stats.armor;
            result.magic_resist = stats.magic_resist;
        }
        result.item_ids.reserve(unit->items.size());
        for (const auto& item : unit->items) result.item_ids.push_back(item.api_name);
        (void)on_board;
        (void)slot;
        return result;
    };

    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        const auto& source = impl_->player_envs[i];
        auto& target = snapshot.players[i];
        auto* semantic_target = semantic_carrier
            ? &semantic_carrier->players[i] : nullptr;
        auto* semantic_strategic = semantic_target
            ? &semantic_target->strategic_state : nullptr;
        target.player_id = static_cast<std::int32_t>(i);
        if (semantic_target) semantic_target->player_id = static_cast<std::int32_t>(i);
        target.hp = source.info.hp;
        if (semantic_target) semantic_target->hp = source.info.hp;
        target.damage_taken = source.info.damage_taken;
        if (semantic_target) semantic_target->damage_taken = source.info.damage_taken;
        target.alive = source.info.alive;
        if (semantic_target) semantic_target->alive = source.info.alive;
        target.wins = source.info.wins;
        if (semantic_target) semantic_target->wins = source.info.wins;
        target.losses = source.info.losses;
        if (semantic_target) semantic_target->losses = source.info.losses;
        target.placement = source.info.placement;
        if (semantic_target) semantic_target->placement = source.info.placement;
        target.opponent_id = source.info.opponent_id;
        target.matchup_id = source.info.matchup_id;
        target.matchup_side = source.info.matchup_side;
        target.board_transform_id = source.info.board_transform_id;
        target.matchup_round = source.info.matchup_round;
        target.matchup_sequence = source.info.matchup_sequence;
        if (semantic_target) semantic_target->opponent_id = source.info.opponent_id;
        target.gold = source.economy.gold;
        if (semantic_target) semantic_target->gold = source.economy.gold;
        target.level = source.economy.level;
        if (semantic_target) semantic_target->level = source.economy.level;
        target.xp = source.economy.xp;
        if (semantic_target) semantic_target->xp = source.economy.xp;
        target.win_streak = source.economy.win_streak;
        if (semantic_target) semantic_target->win_streak = source.economy.win_streak;
        target.loss_streak = source.economy.loss_streak;
        if (semantic_target) semantic_target->loss_streak = source.economy.loss_streak;
        target.gold_before_interest = source.economy.gold_before_interest;
        if (semantic_target) semantic_target->gold_before_interest = source.economy.gold_before_interest;
        target.interest_if_resolved_now = impl_->economy_engine.get_interest(source.economy.gold);
        if (semantic_target) semantic_target->interest_if_resolved_now = impl_->economy_engine.get_interest(source.economy.gold);
        target.board_power = impl_->board_power(i);
        target.synergy_score = impl_->synergy_score(i);
        // Recompute board diagnostics from the current board. PlayerInfo's
        // cached fields are not guaranteed to have been refreshed on every
        // action and may remain at their zero-initialized defaults.
        const auto board_eval = impl_->board_evaluation(i);
        target.positioning_score = board_eval.total_score;
        target.board_quality_score = board_eval.total_score;
        if (semantic_target) semantic_target->board_quality_score = board_eval.total_score;
        target.board_positional_score = board_eval.positional_score;
        if (semantic_target) semantic_target->board_positional_score = board_eval.positional_score;
        target.board_structural_score = board_eval.structural_score;
        if (semantic_target) semantic_target->board_structural_score = board_eval.structural_score;
        // Per-action deltas are derived by comparing consecutive snapshots.
        target.board_quality_delta = 0.0;
        target.board_exposed_carries = board_eval.exposed_carry_count;
        if (semantic_target) semantic_target->board_exposed_carries = board_eval.exposed_carry_count;
        target.board_frontline_count = board_eval.frontline_count;
        if (semantic_target) semantic_target->board_frontline_count = board_eval.frontline_count;
        target.board_isolated_frontline_count = board_eval.isolated_frontline_count;
        if (semantic_target) semantic_target->board_isolated_frontline_count = board_eval.isolated_frontline_count;
        target.board_important_bench_units_unplayed =
            board_eval.important_bench_units_unplayed;
        if (semantic_target) semantic_target->board_important_bench_units_unplayed = board_eval.important_bench_units_unplayed;
        target.board_frontline_lane_count = board_eval.frontline_lane_count;
        if (semantic_target) semantic_target->board_frontline_lane_count = board_eval.frontline_lane_count;
        target.board_exposed_main_carries = board_eval.exposed_main_carry_count;
        if (semantic_target) semantic_target->board_exposed_main_carries = board_eval.exposed_main_carry_count;
        target.board_fragile_frontline_count = board_eval.fragile_frontline_count;
        if (semantic_target) semantic_target->board_fragile_frontline_count = board_eval.fragile_frontline_count;
        target.board_missing_frontline_count = board_eval.missing_frontline_count;
        if (semantic_target) semantic_target->board_missing_frontline_count = board_eval.missing_frontline_count;
        target.board_missing_backline_count = board_eval.missing_backline_count;
        if (semantic_target) semantic_target->board_missing_backline_count = board_eval.missing_backline_count;
        target.board_active_trait_count = board_eval.active_trait_count;
        if (semantic_target) semantic_target->board_active_trait_count = board_eval.active_trait_count;
        target.board_strategic_fit_score = board_eval.strategic_fit_score;
        if (semantic_target) semantic_target->board_strategic_fit_score = board_eval.strategic_fit_score;
        target.board_unit_quality_score = board_eval.unit_quality_score;
        if (semantic_target) semantic_target->board_unit_quality_score = board_eval.unit_quality_score;
        target.board_trait_coherence_score = board_eval.trait_coherence_score;
        if (semantic_target) semantic_target->board_trait_coherence_score = board_eval.trait_coherence_score;
        target.round_gold = source.economy.round_gold;
        target.round_base_gold = source.economy.round_base_gold;
        target.round_interest = source.economy.round_interest;
        target.round_streak_gold = source.economy.round_streak_gold;
        target.round_win_gold = source.economy.last_round_win_gold;
        target.actions_taken_this_round = source.actions_taken_this_round;
        if (semantic_target) semantic_target->actions_taken_this_round = source.actions_taken_this_round;
        target.board_move_age = source.board_move_age;
        if (semantic_target) semantic_target->board_move_age = source.board_move_age;
        target.masks = source.action_masks;

        const auto& anti_loop_history = source.anti_loop.history();
        auto& anti_loop_projection = target.anti_loop_history;
        anti_loop_projection.current_round = anti_loop_history.current_round;
        anti_loop_projection.state_window_rounds = anti_loop_history.state_window_rounds;
        const auto identity_json = [](const std::optional<decision::UnitIdentity>& identity) {
            if (!identity) return nlohmann::json(nullptr);
            nlohmann::json value;
            value["uuid"] = identity->uuid ? nlohmann::json(*identity->uuid) : nlohmann::json(nullptr);
            value["id"] = identity->id ? nlohmann::json(*identity->id) : nlohmann::json(nullptr);
            value["textual_id"] = identity->textual_id ? nlohmann::json(*identity->textual_id) : nlohmann::json(nullptr);
            value["star"] = identity->star;
            return value;
        };
        const auto signature_fingerprint = [&](const decision::PositionSignature& signature) {
            nlohmann::json value;
            value["board"] = nlohmann::json::array();
            value["bench"] = nlohmann::json::array();
            for (const auto& identity : signature.board) value["board"].push_back(identity_json(identity));
            for (const auto& identity : signature.bench) value["bench"].push_back(identity_json(identity));
            return semantic::sha256_hex(value.dump(-1, ' ', false));
        };
        anti_loop_projection.position_history_hashes.reserve(anti_loop_history.position_history.size());
        anti_loop_projection.position_history.reserve(anti_loop_history.position_history.size());
        for (const auto& signature : anti_loop_history.position_history) {
            AntiLoopPositionSnapshot position;
            position.fingerprint = signature_fingerprint(signature);
            for (std::size_t slot = 0; slot < signature.board.size(); ++slot)
                position.board_unit_identities[slot] = identity_json(signature.board[slot]).dump(-1, ' ', false);
            for (std::size_t slot = 0; slot < signature.bench.size(); ++slot)
                position.bench_unit_identities[slot] = identity_json(signature.bench[slot]).dump(-1, ' ', false);
            anti_loop_projection.position_history_hashes.push_back(position.fingerprint);
            anti_loop_projection.position_history.push_back(std::move(position));
        }
        const auto project_move = [](const decision::MoveRecord& move) {
            AntiLoopMoveSnapshot row;
            row.move_type = move.move_type;
            row.source = move.source;
            row.target = move.target;
            if (move.unit && move.unit->uuid) row.unit_uuid = *move.unit->uuid;
            if (move.displaced_unit && move.displaced_unit->uuid)
                row.displaced_unit_uuid = *move.displaced_unit->uuid;
            return row;
        };
        anti_loop_projection.move_history.reserve(anti_loop_history.move_history.size());
        for (const auto& move : anti_loop_history.move_history)
            anti_loop_projection.move_history.push_back(project_move(move));
        anti_loop_projection.blocked_moves.reserve(anti_loop_history.blocked_moves.size());
        for (const auto& blocked : anti_loop_history.blocked_moves)
            anti_loop_projection.blocked_moves.push_back(project_move(blocked.move));
        anti_loop_projection.state_visit_hashes.reserve(anti_loop_history.state_visits.size());
        anti_loop_projection.state_visit_counts.reserve(anti_loop_history.state_visits.size());
        anti_loop_projection.state_visit_rounds.reserve(anti_loop_history.state_visits.size());
        anti_loop_projection.state_visit_repeated.reserve(anti_loop_history.state_visits.size());
        for (const auto& visit : anti_loop_history.state_visits) {
            anti_loop_projection.state_visit_hashes.push_back(signature_fingerprint(visit.signature));
            anti_loop_projection.state_visit_counts.push_back(visit.visits);
            anti_loop_projection.state_visit_rounds.push_back(visit.last_seen_round);
            anti_loop_projection.state_visit_repeated.push_back(visit.repeated);
        }

        auto& strategic = target.strategic_state;
        strategic.episode_id = impl_->episode_id;
        if (semantic_strategic) semantic_strategic->episode_id = impl_->episode_id;
        strategic.player_decision_sequence = impl_->player_decision_sequences[i];
        if (semantic_strategic) semantic_strategic->player_decision_sequence = impl_->player_decision_sequences[i];
        strategic.strategic_context_sequence = impl_->strategic_context_sequences[i];
        if (semantic_strategic) semantic_strategic->strategic_context_sequence = impl_->strategic_context_sequences[i];
        strategic.strategic_refresh_failed =
            !impl_->strategic_refresh_failure_reasons[i].empty();
        if (semantic_strategic) semantic_strategic->strategic_refresh_failed = !impl_->strategic_refresh_failure_reasons[i].empty();
        strategic.strategic_refresh_failure_reason =
            impl_->strategic_refresh_failure_reasons[i];
        if (semantic_strategic) semantic_strategic->strategic_refresh_failure_reason = impl_->strategic_refresh_failure_reasons[i];
        strategic.pivot_generation_diagnostic_for_diagnostics =
            impl_->strategic_pivot_generation_diagnostics[i];
        const auto& planner_runtime = impl_->composition_intelligence_players[i];
        strategic.composition_candidate_set_json =
            planner_runtime.composition_candidate_set_json_for(
                impl_->episode_id, static_cast<std::int32_t>(i),
                snapshot.round, impl_->strategic_context_sequences[i]);
        if (semantic_strategic)
            semantic_strategic->composition_candidate_set_json =
                strategic.composition_candidate_set_json;
        strategic.planner_outputs_valid = planner_runtime.planner_outputs_valid;
        if (semantic_strategic) semantic_strategic->planner_outputs_valid = planner_runtime.planner_outputs_valid;
        strategic.planner_output_sequence = planner_runtime.lineup.sequence;
        if (semantic_strategic) semantic_strategic->planner_output_sequence = planner_runtime.lineup.sequence;
        strategic.opportunity_costs = impl_->strategic_opportunity_costs[i];
        if (semantic_strategic) semantic_strategic->opportunity_costs = impl_->strategic_opportunity_costs[i];
        strategic.opportunity_cost_available = !strategic.opportunity_costs.empty();
        if (semantic_strategic) semantic_strategic->opportunity_cost_available = !strategic.opportunity_costs.empty();
        if (planner_runtime.planner_outputs_valid) {
            for (const auto& priority : planner_runtime.unit_priorities.units) {
                strategic.unit_priorities.push_back({
                    priority.champion_id,
                    static_cast<std::int32_t>(priority.intent),
                    static_cast<std::int32_t>(priority.relation),
                    priority.priority,
                    priority.target_star,
                    priority.sale_restricted,
                    std::isfinite(priority.confidence)
                        ? std::clamp(priority.confidence, 0.0, 1.0) : 0.0
                });
            if (semantic_strategic) semantic_strategic->unit_priorities.push_back({
                    priority.champion_id,
                    static_cast<std::int32_t>(priority.intent),
                    static_cast<std::int32_t>(priority.relation),
                    priority.priority,
                    priority.target_star,
                    priority.sale_restricted,
                    std::isfinite(priority.confidence)
                        ? std::clamp(priority.confidence, 0.0, 1.0) : 0.0
                });
            }
            for (const auto& slot : planner_runtime.lineup.selected_board) {
                strategic.lineup_selected_unit_ids.push_back(slot.champion_id);
                if (semantic_strategic)
                    semantic_strategic->lineup_selected_unit_ids.push_back(slot.champion_id);
            }
            strategic.lineup_entry_unit_ids = planner_runtime.lineup.entries;
        if (semantic_strategic) semantic_strategic->lineup_entry_unit_ids = planner_runtime.lineup.entries;
            strategic.lineup_exit_unit_ids = planner_runtime.lineup.exits;
        if (semantic_strategic) semantic_strategic->lineup_exit_unit_ids = planner_runtime.lineup.exits;
            strategic.lineup_deferred_unit_ids =
                planner_runtime.lineup.deferred_target_ids;
        if (semantic_strategic) semantic_strategic->lineup_deferred_unit_ids = planner_runtime.lineup.deferred_target_ids;
        }
        strategic.player_id = static_cast<std::int32_t>(i);
        if (semantic_strategic) semantic_strategic->player_id = static_cast<std::int32_t>(i);
        strategic.round = snapshot.round;
        if (semantic_strategic) semantic_strategic->round = snapshot.round;

        std::unordered_map<std::int32_t, std::array<std::int32_t, 4>> owned_by_star;
        const auto count_owned_copy = [&owned_by_star](const std::optional<UnitInstance>& unit) {
            if (!unit) return;
            const auto star = static_cast<std::size_t>(std::clamp(unit->star, 1, 3));
            ++owned_by_star[unit->champion_internal_id][star];
        };
        for (const auto& unit : source.board) count_owned_copy(unit);
        for (const auto& unit : source.bench) count_owned_copy(unit);
        std::vector<std::int32_t> copy_progress_ids;
        copy_progress_ids.reserve(owned_by_star.size());
        for (const auto& [champion_id, _] : owned_by_star)
            copy_progress_ids.push_back(champion_id);
        std::sort(copy_progress_ids.begin(), copy_progress_ids.end());
        for (const auto champion_id : copy_progress_ids) {
            const auto& counts = owned_by_star.at(champion_id);
            std::int32_t highest_star = 3;
            while (highest_star > 0 && counts[static_cast<std::size_t>(highest_star)] == 0)
                --highest_star;
            strategic.unit_copy_progress.push_back(AuditUnitCopyProgressSnapshot{
                champion_id,
                strategy::owned_star_equivalent_copies(counts),
                strategy::copies_toward_next_star(counts, highest_star),
                highest_star
            });
            if (semantic_strategic) semantic_strategic->unit_copy_progress.push_back(AuditUnitCopyProgressSnapshot{
                champion_id,
                strategy::owned_star_equivalent_copies(counts),
                strategy::copies_toward_next_star(counts, highest_star),
                highest_star
            });
        }

        const auto active_composition =
            impl_->composition_intelligence_players[i].active.current();
        if (active_composition && active_composition->version > 0 &&
            !active_composition->candidate.composition_id.empty()) {
            const auto& candidate = active_composition->candidate;
            strategic.active_composition_valid = true;
        if (semantic_strategic) semantic_strategic->active_composition_valid = true;
            strategic.active_composition_id = candidate.composition_id;
        if (semantic_strategic) semantic_strategic->active_composition_id = candidate.composition_id;
            strategic.active_composition_version = active_composition->version;
        if (semantic_strategic) semantic_strategic->active_composition_version = active_composition->version;
            strategic.active_source_sequence = candidate.source_sequence;
            for (const auto& unit : candidate.units) {
                strategic.active_unit_ids.push_back(unit.champion_id);
            if (semantic_strategic) semantic_strategic->active_unit_ids.push_back(unit.champion_id);
                if (unit.core) strategic.active_core_unit_ids.push_back(unit.champion_id);
            if (semantic_strategic) semantic_strategic->active_core_unit_ids.push_back(unit.champion_id);
            }
        }

        const auto& target_level_plan = planner_runtime.target_level_plan;
        CompositionTargetLevelEvidenceSnapshot target_level_evidence_snapshot;
        const auto& target_evidence = target_level_plan.evidence;
        if (target_evidence.round) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Round;
            target_level_evidence_snapshot.round = *target_evidence.round;
        }
        if (target_evidence.stage) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Stage;
            target_level_evidence_snapshot.stage = *target_evidence.stage;
        }
        if (target_evidence.current_level) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::CurrentLevel;
            target_level_evidence_snapshot.current_level = *target_evidence.current_level;
        }
        if (target_evidence.gold) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Gold;
            target_level_evidence_snapshot.gold = *target_evidence.gold;
        }
        if (target_evidence.hp) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::Hp;
            target_level_evidence_snapshot.hp = *target_evidence.hp;
        }
        if (target_evidence.board_strength) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::BoardStrength;
            target_level_evidence_snapshot.board_strength = *target_evidence.board_strength;
        }
        if (target_evidence.main_carry_cost) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::MainCarryCost;
            target_level_evidence_snapshot.main_carry_cost = *target_evidence.main_carry_cost;
        }
        if (target_evidence.main_carry_available) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::MainCarryAvailability;
            target_level_evidence_snapshot.main_carry_available =
                *target_evidence.main_carry_available;
        }
        if (target_evidence.available_target_units) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::AvailableTargetUnits;
            target_level_evidence_snapshot.available_target_units =
                *target_evidence.available_target_units;
        }
        if (target_evidence.target_unit_count) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::TargetUnitCount;
            target_level_evidence_snapshot.target_unit_count = *target_evidence.target_unit_count;
        }
        if (target_evidence.target_unit_cost_total) {
            target_level_evidence_snapshot.available_mask |=
                CompositionTargetLevelEvidenceSnapshot::TargetUnitCostTotal;
            target_level_evidence_snapshot.target_unit_cost_total =
                *target_evidence.target_unit_cost_total;
        }
        strategic.composition_target_level_evidence = target_level_evidence_snapshot;
        if (semantic_strategic)
            semantic_strategic->composition_target_level_evidence =
                target_level_evidence_snapshot;

        const bool target_plan_attached = active_composition &&
            target_level_plan.composition_id == active_composition->candidate.composition_id &&
            target_level_plan.composition_version == active_composition->version;
        const bool target_plan_selected = target_plan_attached && target_level_plan.valid;
        const bool target_plan_evidence_matches_snapshot =
            target_evidence.round && *target_evidence.round == snapshot.round &&
            target_evidence.stage && *target_evidence.stage == snapshot.stage &&
            target_evidence.current_level &&
                *target_evidence.current_level == source.economy.level &&
            target_evidence.gold && *target_evidence.gold == source.economy.gold &&
            target_evidence.hp &&
                std::abs(*target_evidence.hp - static_cast<double>(source.info.hp)) <= 1e-6 &&
            target_evidence.board_strength &&
                std::abs(*target_evidence.board_strength - board_eval.total_score) <= 1e-6;
        const bool target_plan_evidence_current =
            target_plan_selected && target_level_plan.evidence_current &&
            target_plan_evidence_matches_snapshot;
        const auto assign_target_level_plan = [&](auto& carrier) {
            carrier.composition_target_level_valid = target_plan_selected;
            carrier.composition_target_level_evidence_current =
                target_plan_evidence_current;
            carrier.composition_target_level_composition_id =
                target_level_plan.composition_id;
            carrier.composition_target_level =
                target_plan_selected ? target_level_plan.target_level : 0;
            carrier.composition_target_level_previous = target_level_plan.previous_target_level;
            carrier.composition_target_level_revision_reason =
                target_level_plan.revision_reason;
            carrier.composition_target_level_plan_version = target_level_plan.version;
            carrier.composition_target_level_composition_version =
                target_level_plan.composition_version;
            carrier.composition_target_level_selected_round =
                target_level_plan.selected_round;
            carrier.composition_target_level_reason = target_level_plan.reason;
            carrier.composition_target_level_provenance = target_level_plan.provenance;
            carrier.composition_target_level_evidence = target_level_evidence_snapshot;
        };
        assign_target_level_plan(strategic);
        if (semantic_strategic) assign_target_level_plan(*semantic_strategic);

        const auto& commitment = impl_->strategic_planner_commitments[i];
        if (!commitment.composition_direction.empty()) {
            strategic.direction_valid = true;
        if (semantic_strategic) semantic_strategic->direction_valid = true;
            strategic.direction_identity = commitment.composition_direction;
        if (semantic_strategic) semantic_strategic->direction_identity = commitment.composition_direction;
            strategic.direction_selected_round = commitment.selected_round;
        }

        if (impl_->strategic_runtimes[i]) {
            const auto& anchors = impl_->strategic_runtimes[i]->machine().anchors();
            if (anchors.direction_anchor.is_valid()) {
                strategic.direction_valid = true;
        if (semantic_strategic) semantic_strategic->direction_valid = true;
                strategic.direction_identity = anchors.direction_anchor.identity;
        if (semantic_strategic) semantic_strategic->direction_identity = anchors.direction_anchor.identity;
                strategic.direction_value_for_diagnostics =
                    anchors.direction_anchor.direction;
                strategic.direction_reference_unit_ids =
                    anchors.direction_anchor.reference_unit_ids;
        if (semantic_strategic) semantic_strategic->direction_reference_unit_ids = anchors.direction_anchor.reference_unit_ids;
            }
            if (anchors.pivot_candidate.is_valid()) {
                strategic.pivot_candidate_valid = true;
        if (semantic_strategic) semantic_strategic->pivot_candidate_valid = true;
                strategic.pivot_candidate_identity = anchors.pivot_candidate.identity;
        if (semantic_strategic) semantic_strategic->pivot_candidate_identity = anchors.pivot_candidate.identity;
                strategic.pivot_target_composition_identity =
                    anchors.pivot_candidate.target_composition_identity;
        if (semantic_strategic) semantic_strategic->pivot_target_composition_identity = anchors.pivot_candidate.target_composition_identity;
                strategic.pivot_source_composition_version =
                    anchors.pivot_candidate.source_composition_version;
        if (semantic_strategic) semantic_strategic->pivot_source_composition_version = anchors.pivot_candidate.source_composition_version;
                strategic.pivot_reference_unit_ids =
                    anchors.pivot_candidate.reference_unit_ids;
        if (semantic_strategic) semantic_strategic->pivot_reference_unit_ids = anchors.pivot_candidate.reference_unit_ids;
            }
        }

        for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
            target.board[slot] = describe_unit(
                source.board[slot] ? &*source.board[slot] : nullptr, true, slot
            );
            if (semantic_target) semantic_target->board[slot] = target.board[slot];
        }
        for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
            target.bench[slot] = describe_unit(
                source.bench[slot] ? &*source.bench[slot] : nullptr, false, slot
            );
            if (semantic_target) semantic_target->bench[slot] = target.bench[slot];
        }
        for (std::size_t slot = 0; slot < kShopSlots; ++slot) {
            target.shop[slot] = describe_unit(source.shop->get_unit(static_cast<std::int32_t>(slot)), false, slot);
            if (semantic_target) semantic_target->shop[slot] = target.shop[slot];
            target.shop_offer_revisions[slot] = source.shop->offer_revisions()[slot];
        if (semantic_target) semantic_target->shop_offer_revisions[slot] = source.shop->offer_revisions()[slot];
        }
        if (source.item_engine) {
            target.item_components = source.item_engine->components();
        if (semantic_target) semantic_target->item_components = source.item_engine->components();
            target.item_inventory = source.item_engine->inventory();
        if (semantic_target) semantic_target->item_inventory = source.item_engine->inventory();
            const auto append_counts = [](const std::vector<std::string>& ids, std::vector<AuditItemCount>& counts) {
                for (const auto& id : ids) { const auto found = std::find_if(counts.begin(), counts.end(), [&id](const AuditItemCount& row) { return row.catalog_id == id; }); if (found == counts.end()) counts.push_back(AuditItemCount{id, 1}); else ++found->count; }
            };
            append_counts(target.item_components, target.item_component_counts);
            append_counts(target.item_inventory, target.item_inventory_counts);
            const auto append_equipment = [&target, semantic_target](const std::optional<UnitInstance>& unit, const char* location, std::size_t slot) {
                if (!unit || unit->uuid.empty()) return;
                for (const auto& item : unit->items) {
                    const AuditEquippedItemSnapshot equipped{
                        unit->uuid, location, static_cast<std::int32_t>(slot), item.api_name};
                    target.equipped_items.push_back(equipped);
                    if (semantic_target) semantic_target->equipped_items.push_back(equipped);
                }
            };
            for (std::size_t slot = 0; slot < source.board.size(); ++slot) append_equipment(source.board[slot], "board", slot);
            for (std::size_t slot = 0; slot < source.bench.size(); ++slot) append_equipment(source.bench[slot], "bench", slot);
            if (impl_->item_catalog) {
                for (const auto& component : impl_->item_catalog->components) {
                    target.item_component_catalog.push_back(component.first);
                    if (semantic_target)
                        semantic_target->item_component_catalog.push_back(component.first);
                }
            }
            if (const auto* pending = source.item_engine->pending_anvil()) {
                target.pending_anvil = true;
        if (semantic_target) semantic_target->pending_anvil = true;
                target.pending_anvil_sequence = pending->sequence;
        if (semantic_target) semantic_target->pending_anvil_sequence = pending->sequence;
                target.pending_anvil_kind = static_cast<std::int32_t>(pending->kind);
        if (semantic_target) semantic_target->pending_anvil_kind = static_cast<std::int32_t>(pending->kind);
                target.pending_anvil_options = pending->options;
        if (semantic_target) semantic_target->pending_anvil_options = pending->options;
            }

            if (impl_->item_catalog) {
                const auto& item_catalog = *impl_->item_catalog;
                for (std::size_t component = 0; component < 10; ++component) {
                    double count = 0.0;
                    if (component < item_catalog.components.size()) {
                        const auto& id = item_catalog.components[component].first;
                        count = static_cast<double>(std::count(
                            source.item_engine->components().begin(),
                            source.item_engine->components().end(), id));
                    }
                    target.item_component_features[component] =
                        static_cast<float>(std::clamp(count / 6.0, 0.0, 1.0));
        if (semantic_target) semantic_target->item_component_features[component] = static_cast<float>(std::clamp(count / 6.0, 0.0, 1.0));
                }

                for (std::size_t slot = 0; slot < 9; ++slot) {
                    if (slot >= source.item_engine->inventory().size()) continue;
                    if (const auto* definition =
                            source.item_engine->find(source.item_engine->inventory()[slot])) {
                        target.item_inventory_features[slot] =
                            encode_item_semantic_features(*definition);
        if (semantic_target) semantic_target->item_inventory_features[slot] = encode_item_semantic_features(*definition);
                    }
                }
                target.item_recipe_features = impl_->recipe_observation_features;
        if (semantic_target) semantic_target->item_recipe_features = impl_->recipe_observation_features;

                const auto profiles = impl_->semantic_item_unit_profiles(i);
                std::unordered_map<std::string, const items::UnitProfile*> profile_by_uuid;
                profile_by_uuid.reserve(profiles.size());
                for (const auto& profile : profiles)
                    profile_by_uuid.emplace(profile.uuid, &profile);
                std::array<const items::UnitProfile*, kBoardSlots + kBenchSlots>
                    profile_by_target{};
                for (std::size_t slot = 0; slot < kBoardSlots; ++slot) {
                    if (!source.board[slot]) continue;
                    const auto found = profile_by_uuid.find(source.board[slot]->uuid);
                    if (found != profile_by_uuid.end()) profile_by_target[slot] = found->second;
                }
                for (std::size_t slot = 0; slot < kBenchSlots; ++slot) {
                    if (!source.bench[slot]) continue;
                    const auto found = profile_by_uuid.find(source.bench[slot]->uuid);
                    if (found != profile_by_uuid.end())
                        profile_by_target[kBoardSlots + slot] = found->second;
                }
                auto& fit_cache = impl_->strategic_item_fit_caches[i];
                if (!fit_cache || !fit_cache->uses(source.item_engine.get())) {
                    fit_cache = std::make_unique<items::ItemFitCache>(
                        source.item_engine.get());
                }
                for (std::size_t item_slot = 0; item_slot < 9; ++item_slot) {
                    if (item_slot >= source.item_engine->inventory().size()) continue;
                    const auto& item_id = source.item_engine->inventory()[item_slot];
                    for (std::size_t target_slot = 0;
                         target_slot < profile_by_target.size(); ++target_slot) {
                        const auto* profile = profile_by_target[target_slot];
                        if (!profile) continue;
                        const double fit = fit_cache->get(item_id, *profile, profile_batch_id);
                        target.item_inventory_target_fit[item_slot][target_slot] =
                            static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
                        if (semantic_target)
                            semantic_target->item_inventory_target_fit[item_slot][target_slot] =
                                static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
                    }
                }

                std::array<bool, 100> recipe_available{};
                for (std::size_t first = 0; first < 10; ++first) {
                    for (std::size_t second = first; second < 10; ++second) {
                        bool available = false;
                        if (first < item_catalog.components.size() &&
                            second < item_catalog.components.size()) {
                            available = source.item_engine->can_craft(
                                item_catalog.components[first].first,
                                item_catalog.components[second].first);
                        }
                        recipe_available[first * 10 + second] = available;
                        recipe_available[second * 10 + first] = available;
                    }
                }
                for (std::size_t recipe = 0; recipe < 100; ++recipe) {
                    const auto& item_id = impl_->recipe_observation_item_ids[recipe];
                    if (!recipe_available[recipe] || item_id.empty()) continue;
                    for (std::size_t target_slot = 0;
                         target_slot < profile_by_target.size(); ++target_slot) {
                        const auto* profile = profile_by_target[target_slot];
                        if (!profile) continue;
                        const double fit = fit_cache->get(item_id, *profile, profile_batch_id);
                        target.item_recipe_target_fit[recipe][target_slot] =
                            static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
                        if (semantic_target)
                            semantic_target->item_recipe_target_fit[recipe][target_slot] =
                                static_cast<float>(std::clamp(fit / 50.0, 0.0, 1.0));
                    }
                }

                if (const auto* pending = source.item_engine->pending_anvil()) {
                    for (std::size_t option_index = 0;
                         option_index < pending->options.size() && option_index < 9;
                         ++option_index) {
                        const auto& option_id = pending->options[option_index];
                        auto& features = target.pending_anvil_option_features[option_index];
                        double best_fit = 0.0;
                        if (pending->kind == items::ItemAnvilKind::COMPONENT) {
                            const auto component = std::find_if(
                                item_catalog.components.begin(), item_catalog.components.end(),
                                [&](const auto& entry) { return entry.first == option_id; });
                            if (component != item_catalog.components.end()) {
                                const auto component_index = static_cast<std::size_t>(
                                    std::distance(item_catalog.components.begin(), component));
                                if (component_index < 10) features[component_index] = 1.0f;
                            }
                            for (const auto& candidate_item : item_catalog.items) {
                                if (candidate_item.recipe_components[0] != option_id &&
                                    candidate_item.recipe_components[1] != option_id) continue;
                                for (const auto& profile : profiles)
                                    best_fit = std::max(best_fit,
                                        fit_cache->get(candidate_item.id, profile, profile_batch_id));
                            }
                        } else if (const auto* definition = source.item_engine->find(option_id)) {
                            const std::array<double, 10> stats{
                                definition->attack_damage / 100.0,
                                definition->attack_speed / 2.0,
                                definition->ability_power / 100.0,
                                definition->critical_strike_chance,
                                definition->critical_strike_damage / 2.0,
                                definition->max_health / 2000.0,
                                definition->armor / 100.0,
                                definition->magic_resist / 100.0,
                                definition->omnivamp,
                                definition->damage_amplification
                            };
                            for (std::size_t stat = 0; stat < stats.size(); ++stat)
                                features[stat] = static_cast<float>(
                                    std::clamp(stats[stat], 0.0, 1.0));
                            for (const auto& profile : profiles)
                                best_fit = std::max(best_fit,
                                    fit_cache->get(option_id, profile, profile_batch_id));
                        }
                        features[10] = static_cast<float>(
                            std::clamp(best_fit / 20.0, 0.0, 1.0));
                        if (semantic_target)
                            semantic_target->pending_anvil_option_features[option_index] = features;
                    }
                }
            }
            const auto& retirement = source.item_engine->retirement_snapshot();
            target.item_ownership_retired = retirement.retired;
            append_counts(retirement.components, target.retired_item_component_counts);
            append_counts(retirement.inventory, target.retired_item_inventory_counts);
            for (const auto& retired_item : retirement.equipped) {
                const auto found = std::find_if(
                    target.retired_equipped_item_counts.begin(),
                    target.retired_equipped_item_counts.end(),
                    [&](const AuditRetiredEquippedItemCount& row) {
                        return row.unit_uuid == retired_item.unit_uuid &&
                            row.catalog_id == retired_item.catalog_id;
                    });
                if (found == target.retired_equipped_item_counts.end()) {
                    target.retired_equipped_item_counts.push_back(
                        AuditRetiredEquippedItemCount{retired_item.unit_uuid, retired_item.catalog_id, 1});
                } else {
                    ++found->count;
                }
            }
            for (const auto& retired_anvil : retirement.pending_anvils) {
                target.retired_pending_anvils.push_back(AuditRetiredAnvilSnapshot{
                    retired_anvil.sequence,
                    static_cast<std::int32_t>(retired_anvil.kind),
                    retired_anvil.options
                });
            }
        }
        target.last_item_action_kind = source.last_item_action.kind;
        target.last_item_id = source.last_item_action.item_id;
        target.last_item_first_component = source.last_item_action.first_component;
        target.last_item_second_component = source.last_item_action.second_component;
        target.last_item_target_uuid = source.last_item_action.target_uuid;
        target.last_item_target_slot = source.last_item_action.target_slot;
        target.last_item_target_on_board = source.last_item_action.target_on_board;
        target.last_item_fit = source.last_item_action.fit;
        target.last_item_immediate_strength = source.last_item_action.immediate_strength;
        target.last_item_role_alignment = source.last_item_action.role_alignment;
        target.last_item_assignment_reward = source.last_item_action.assignment_reward;
    }
    return snapshot;
}

AuditSnapshot TFTEngine::get_audit_snapshot(
    SemanticProjectionCarrier* semantic_carrier
) const {
    if (semantic_carrier)
        *semantic_carrier = get_semantic_projection();
    return get_audit_snapshot();
}

bool TFTEngine::set_unit_for_testing(
    std::int32_t player_id,
    bool on_board,
    std::int32_t slot,
    const std::string& champion_api_name,
    std::int32_t star
) {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        star < 1 || star > 3) {
        return false;
    }

    const auto player_index = static_cast<std::size_t>(player_id);
    const auto* definition =
        impl_->catalog->find_by_api_name(champion_api_name);
    if (!definition) return false;

    auto unit = impl_->unit_factory->create(definition->internal_id);
    unit.star = star;

    if (on_board) {
        if (slot < 0 || static_cast<std::size_t>(slot) >= kBoardSlots)
            return false;
        impl_->player_envs[player_index].board[static_cast<std::size_t>(slot)] =
            std::move(unit);
        impl_->player_envs[player_index].board_move_age[static_cast<std::size_t>(slot)] = kActionMemoryHorizon;
    } else {
        if (slot < 0 || static_cast<std::size_t>(slot) >= kBenchSlots)
            return false;
        impl_->player_envs[player_index].bench[static_cast<std::size_t>(slot)] =
            std::move(unit);
    }

    impl_->register_position_state(player_index);
    // Keep derived strategy/composition data coherent with test-only fixture
    // mutations. SELL reward reads the current core-unit set before transition.
    impl_->refresh_native_strategic_state(player_index);
    impl_->refresh_masks(player_index);
    return true;
}

CombatTeam TFTEngine::get_combat_team_for_testing(
    std::int32_t player_id, UnitTeam team
) const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby)
        throw std::out_of_range("Player ID invalido para snapshot de combate.");
    if (team != UnitTeam::PLAYER_A && team != UnitTeam::PLAYER_B)
        throw std::invalid_argument("Time invalido para snapshot de combate.");
    CombatTeam output{};
    int next_unit_id = 0;
    impl_->append_combat_team(static_cast<std::size_t>(player_id), team, output, next_unit_id);
    return output;
}

bool TFTEngine::set_shop_offer_for_testing(
    std::int32_t player_id, std::int32_t slot,
    const std::string& champion_api_name
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        slot < 0 || static_cast<std::size_t>(slot) >= kShopSlots)
        return false;
    const auto* definition = impl_->catalog->find_by_api_name(champion_api_name);
    if (!definition) return false;
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    if (!player.shop) return false;
    auto unit = impl_->unit_factory->create(definition->internal_id);
    if (!player.shop->set_offer_for_testing(slot, std::move(unit))) return false;
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::set_unit_items_for_testing(
    std::int32_t player_id,
    bool on_board,
    std::int32_t slot,
    const std::vector<CombatItem>& items
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        slot < 0 || items.size() > 3) {
        return false;
    }
    const auto valid_bonus = [](float value) {
        return std::isfinite(value) && value >= 0.0f;
    };
    for (const auto& item : items) {
        if (item.api_name.empty() || item.name.empty() ||
            !valid_bonus(item.attack_damage) || !valid_bonus(item.ability_power) ||
            !valid_bonus(item.attack_speed) ||
            !valid_bonus(item.critical_strike_chance) ||
            !valid_bonus(item.critical_strike_damage) ||
            !valid_bonus(item.health) || !valid_bonus(item.armor) ||
            !valid_bonus(item.magic_resist) || !valid_bonus(item.mana) ||
            !valid_bonus(item.omnivamp) ||
            !valid_bonus(item.damage_amplification) ||
            !valid_bonus(item.damage_reduction)) return false;
    }
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    if (on_board) {
        if (static_cast<std::size_t>(slot) >= kBoardSlots ||
            !player.board[static_cast<std::size_t>(slot)]) return false;
        player.board[static_cast<std::size_t>(slot)]->items = items;
    } else {
        if (static_cast<std::size_t>(slot) >= kBenchSlots ||
            !player.bench[static_cast<std::size_t>(slot)]) return false;
        player.bench[static_cast<std::size_t>(slot)]->items = items;
    }
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::grant_item_component(
    std::int32_t player_id, const std::string& component_id
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby)
        return false;
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    if (!player.item_engine || !player.item_engine->add_component(component_id))
        return false;
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::grant_component_anvil_for_testing(
    std::int32_t player_id, std::vector<std::string> options
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby)
        return false;
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    if (!player.item_engine || !player.item_engine->grant_component_anvil(std::move(options)))
        return false;
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::grant_completed_item(
    std::int32_t player_id, const std::string& item_id
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby)
        return false;
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    if (!player.item_engine || !player.item_engine->add_completed_item(item_id))
        return false;
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::add_item_component_for_testing(
    std::int32_t player_id, const std::string& component_id
) {
    return grant_item_component(player_id, component_id);
}

bool TFTEngine::add_completed_item_for_testing(
    std::int32_t player_id, const std::string& item_id
) {
    return grant_completed_item(player_id, item_id);
}

bool TFTEngine::set_player_economy_for_testing(
    std::int32_t player_id, std::int32_t gold,
    std::int32_t level, std::int32_t xp
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        gold < 0 || level < 1 || level > EconomyEngine::MAX_LEVEL || xp < 0)
        return false;
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    player.economy.gold = gold;
    player.economy.level = level;
    player.economy.xp = xp;
    impl_->refresh_masks(static_cast<std::size_t>(player_id));
    return true;
}

bool TFTEngine::set_next_shop_roll_for_testing(
    std::int32_t player_id,
    const std::vector<std::string>& champion_api_names
) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    if (player_id < 0 || static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        champion_api_names.size() != kShopSlots)
        return false;
    std::vector<std::int32_t> ids;
    ids.reserve(kShopSlots);
    for (const auto& name : champion_api_names) {
        const auto* definition = impl_->catalog->find_by_api_name(name);
        if (!definition) return false;
        ids.push_back(definition->internal_id);
    }
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)];
    return player.shop->set_next_roll_for_testing(ids);
}

bool TFTEngine::set_player_hp_for_testing(
    std::int32_t player_id,
    float hp
) {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby ||
        !std::isfinite(hp) || hp < 0.0f) {
        return false;
    }
    auto& player = impl_->player_envs[static_cast<std::size_t>(player_id)].info;
    player.hp = hp;
    player.alive = true;
    player.eliminated = false;
    player.placement.reset();
    impl_->alive_players = 0;
    for (const auto& env : impl_->player_envs) {
        if (env.info.alive) ++impl_->alive_players;
    }
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        impl_->refresh_masks(i);
    }
    return true;
}

bool TFTEngine::set_player_alive_for_testing(
    std::int32_t player_id,
    bool alive
) {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby) {
        return false;
    }

    const auto index = static_cast<std::size_t>(player_id);
    auto& player = impl_->player_envs[index].info;
    if (player.alive && !alive) {
        // Keep test-fixture eliminations consistent with the real native
        // elimination path so terminal StepResults still contain all ranks.
        player.placement = impl_->alive_players;
        if (std::find(impl_->ranking.begin(), impl_->ranking.end(), player_id) ==
            impl_->ranking.end()) {
            impl_->ranking.push_back(player_id);
        }
    } else if (!player.alive && alive) {
        player.placement.reset();
        impl_->ranking.erase(
            std::remove(impl_->ranking.begin(), impl_->ranking.end(), player_id),
            impl_->ranking.end());
    }
    player.alive = alive;
    player.eliminated = !alive;
    if (!alive) {
        player.hp = 0.0f;
        impl_->round_finished[index] = true;
    } else if (player.hp <= 0.0f) {
        player.hp = 100.0f;
    }

    impl_->alive_players = 0;
    for (const auto& env : impl_->player_envs) {
        if (env.info.alive) ++impl_->alive_players;
    }
    for (std::size_t i = 0; i < kPlayersPerLobby; ++i) {
        impl_->refresh_masks(i);
    }
    return true;
}

bool TFTEngine::set_shop_locked(
    std::int32_t player_id,
    bool locked
) {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby) {
        throw std::out_of_range(
            "player_id invalido ao alterar bloqueio da loja."
        );
    }

    return impl_->player_envs[
        static_cast<std::size_t>(player_id)
    ].shop->set_locked(locked);
}

bool TFTEngine::toggle_shop_lock(
    std::int32_t player_id
) {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby) {
        throw std::out_of_range(
            "player_id invalido ao alternar bloqueio da loja."
        );
    }

    return impl_->player_envs[
        static_cast<std::size_t>(player_id)
    ].shop->toggle_lock();
}

bool TFTEngine::is_shop_locked(
    std::int32_t player_id
) const {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    if (player_id < 0 ||
        static_cast<std::size_t>(player_id) >= kPlayersPerLobby) {
        throw std::out_of_range(
            "player_id invalido ao consultar bloqueio da loja."
        );
    }

    return impl_->player_envs[
        static_cast<std::size_t>(player_id)
    ].shop->is_locked();
}

// ============================================================
// OBSERVAÇÕES
// ============================================================

std::vector<float> TFTEngine::get_observations() const {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    return impl_->build_observations();
}

// ============================================================
// ESTRATÉGIAS
// ============================================================



RewardState TFTEngine::get_reward_state(std::int32_t player_id) const {
    if (!impl_ || player_id < 0 ||
        player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) {
        throw std::out_of_range("player_id fora do intervalo.");
    }
    impl_->ensure_open();
    const auto i = static_cast<std::size_t>(player_id);
    RewardState state{};
    state.previous_board_power = impl_->player_envs[i].previous_board_power;
    state.previous_positioning_score = impl_->player_envs[i].previous_positioning_score;
    state.previous_synergy_score = impl_->player_envs[i].previous_synergy_score;
    state.previous_level = impl_->player_envs[i].previous_reward_level;
    // RewardManager.py declares previous_gold but does not update it.
    // Keep the same observable value until the Python contract changes.
    state.previous_gold = 0;
    state.last_combat_reward = impl_->player_envs[i].last_combat_reward;
    state.round_reward = impl_->player_envs[i].round_reward_total;
    state.total_reward = impl_->player_envs[i].total_reward;
    return state;
}

// ============================================================
// MÉTRICAS ANTI-LOOP
// ============================================================

double TFTEngine::get_unit_comp_score(
    std::int32_t player_id,
    const std::string& champion_api_name,
    std::int32_t star
) const {
    if (!impl_ || player_id < 0 ||
        player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) {
        throw std::out_of_range("player_id fora do intervalo.");
    }
    impl_->ensure_open();
    const auto* def = impl_->catalog->find_by_api_name(champion_api_name);
    if (!def || star < 1 || star > 3) return 0.0;
    const auto& runtime = impl_->composition_intelligence_players[static_cast<std::size_t>(player_id)];
    if (!runtime.planner_outputs_valid) return 0.0;
    return unit_composition_score(runtime.unit_priorities, def->internal_id, star);
}
bool TFTEngine::is_core_unit(std::int32_t player_id, const std::string& champion_api_name) const {
    if (!impl_ || player_id < 0 || player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) return false;
    impl_->ensure_open();
    const auto* def = impl_->catalog->find_by_api_name(champion_api_name);
    if (!def) return false;
    const auto& active = impl_->composition_intelligence_players[static_cast<std::size_t>(player_id)].active.current();
    if (!active) return false;
    return std::any_of(active->candidate.units.begin(), active->candidate.units.end(),
        [&](const auto& unit) { return unit.champion_id == def->internal_id && unit.core; });
}
bool TFTEngine::is_core_trait(std::int32_t player_id, const std::string& trait) const {
    if (!impl_ || player_id < 0 || player_id >= static_cast<std::int32_t>(kPlayersPerLobby)) return false;
    impl_->ensure_open();
    const auto& active = impl_->composition_intelligence_players[static_cast<std::size_t>(player_id)].active.current();
    if (!active) return false;
    for (const auto& unit : active->candidate.units) {
        if (!unit.core) continue;
        const auto* definition = impl_->catalog->find_by_id(unit.champion_id);
        if (definition && std::find(definition->traits.begin(), definition->traits.end(), trait) !=
            definition->traits.end()) return true;
    }
    return false;
}

StrategicProfileCaptureMetrics TFTEngine::get_strategic_profile_capture_metrics() const {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    return impl_->strategic_profile_capture_metrics;
}

void TFTEngine::reset_strategic_profile_capture_metrics() {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    impl_->strategic_profile_capture_metrics = {};
}

void TFTEngine::set_strategic_profile_metrics_enabled(bool enabled) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    impl_->strategic_profile_metrics_enabled = enabled;
    if (!enabled) impl_->strategic_profile_capture_metrics = {};
}

void TFTEngine::set_anti_loop_metrics_enabled(bool enabled) {
    if (!impl_) throw std::runtime_error("TFTEngine nao possui estado interno.");
    impl_->ensure_open();
    for (auto& player : impl_->player_envs)
        player.anti_loop.set_metrics_enabled(enabled);
}

std::array<AntiLoopMetrics, kPlayersPerLobby>
TFTEngine::get_anti_loop_metrics() const {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    std::array<AntiLoopMetrics, kPlayersPerLobby> result{};

    for (std::size_t i = 0;
         i < kPlayersPerLobby;
         ++i) {
        const auto metrics =
            impl_->player_envs[i].anti_loop.get_metrics();

        result[i].execution_attempts =
            metrics.execution_attempts;
        result[i].execution_blocks =
            metrics.execution_blocks;
        result[i].blocked_reverse =
            metrics.blocked_reverse;
        result[i].blocked_oscillation =
            metrics.blocked_oscillation;
        result[i].blocked_explicit =
            metrics.blocked_explicit;
        result[i].blocked_bench_board_loop =
            metrics.blocked_bench_board_loop;
        result[i].blocked_cycle =
            metrics.blocked_cycle;
        result[i].board_moves_executed =
            metrics.board_moves_executed;
        result[i].bench_to_board_executed =
            metrics.bench_to_board_executed;

        result[i].mask_board_move_candidates =
            metrics.mask.board_move_candidates;
        result[i].mask_board_move_valid =
            metrics.mask.board_move_valid;
        result[i].mask_board_move_blocked_anti_loop =
            metrics.mask.board_move_blocked_anti_loop;
        result[i].mask_board_move_blocked_seen_state =
            metrics.mask.board_move_blocked_seen_state;
        result[i].mask_bench_move_candidates =
            metrics.mask.bench_move_candidates;
        result[i].mask_bench_move_valid =
            metrics.mask.bench_move_valid;
        result[i].mask_bench_move_blocked_anti_loop =
            metrics.mask.bench_move_blocked_anti_loop;
        result[i].mask_bench_move_blocked_seen_state =
            metrics.mask.bench_move_blocked_seen_state;
        result[i].mask_blocked_reverse = metrics.mask.blocked_reverse;
        result[i].mask_blocked_oscillation = metrics.mask.blocked_oscillation;
        result[i].mask_blocked_explicit = metrics.mask.blocked_explicit;
        result[i].mask_blocked_bench_board_loop =
            metrics.mask.blocked_bench_board_loop;
        result[i].mask_blocked_cycle = metrics.mask.blocked_cycle;
    }

    return result;
}

// ============================================================
// ESTADO PÚBLICO
// ============================================================

PublicState TFTEngine::get_public_state() const {
    if (!impl_) {
        throw std::runtime_error(
            "TFTEngine nao possui estado interno."
        );
    }

    impl_->ensure_open();

    PublicState state{};

    state.stage = impl_->stage;
    state.round = impl_->round + 1;
    state.round_index = impl_->round;
    state.finished = impl_->done;
    state.winner_id = impl_->winner_id;
    state.ranking = impl_->ranking;

    state.players.reserve(kPlayersPerLobby);

    state.alive_players.reserve(
        static_cast<std::size_t>(impl_->alive_players)
    );

    for (const auto& env : impl_->player_envs) {
        const auto& player = env.info;
        state.players.push_back(player);

        if (player.alive) {
            state.alive_players.push_back(player.player_id);
        }
    }

    return state;
}

// ============================================================
// DIMENSÃO DAS OBSERVAÇÕES
// ============================================================

std::size_t TFTEngine::observation_dim() const noexcept {
    return impl_ ? impl_->observation_dim() : 0;
}

// ============================================================
// IDENTIFICADOR DO EPISÓDIO
// ============================================================

std::string TFTEngine::engine_instance_id() const {
    if (!impl_) {
        throw std::runtime_error("TFTEngine nao possui estado interno.");
    }
    impl_->ensure_open();
    return impl_->engine_instance_id;
}

std::uint64_t TFTEngine::episode_id() const noexcept {
    return impl_ ? impl_->episode_id : 0;
}

// ============================================================
// RODADA
// ============================================================

std::uint32_t TFTEngine::round() const noexcept {
    return impl_ ? impl_->round : 0;
}

// ============================================================
// ESTÁGIO
// ============================================================

std::uint32_t TFTEngine::stage() const noexcept {
    return impl_ ? impl_->stage : 1;
}

// ============================================================
// JOGADORES VIVOS
// ============================================================

std::int32_t TFTEngine::alive_players() const noexcept {
    return impl_ ? impl_->alive_players : 0;
}

// ============================================================
// ENCERRAMENTO
// ============================================================

bool TFTEngine::is_done() const noexcept {
    return !impl_ || impl_->done || impl_->closed;
}

// ============================================================
// CONSULTAS AO POOL
// ============================================================

std::int32_t TFTEngine::pool_available(
    std::int32_t champion_internal_id
) const {
    if (!impl_ || !impl_->pool) {
        throw std::runtime_error(
            "UnitPool indisponivel."
        );
    }

    return impl_->pool->available(champion_internal_id);
}

std::int32_t TFTEngine::pool_initial_count(
    std::int32_t champion_internal_id
) const {
    if (!impl_ || !impl_->pool) {
        throw std::runtime_error(
            "UnitPool indisponivel."
        );
    }

    return impl_->pool->initial_count(champion_internal_id);
}

std::int64_t TFTEngine::pool_total_available() const {
    if (!impl_ || !impl_->pool) {
        throw std::runtime_error(
            "UnitPool indisponivel."
        );
    }

    return impl_->pool->total_available();
}

// ============================================================
// FECHAMENTO
// ============================================================

void TFTEngine::close() noexcept {
    if (!impl_) {
        return;
    }

    impl_->closed = true;
    for (auto& player : impl_->player_envs) player.anti_loop.reset();
    impl_->temporal_history.clear();
    impl_->temporal_event_sequence = 0;
    impl_->temporal_history_truncated = false;
    impl_->latest_board_action_event_ids.fill(std::string{});
    impl_->latest_economic_action_event_ids.fill(std::string{});
    impl_->latest_board_action_sequences.fill(0);
    impl_->latest_economic_action_sequences.fill(0);
    impl_->latest_board_action_rounds.fill(0);
    impl_->latest_economic_action_rounds.fill(0);
}

} // namespace tft
