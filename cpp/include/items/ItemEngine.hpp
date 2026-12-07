#pragma once

#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cctype>
#include <iterator>
#include <limits>
#include <optional>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

#include "items/ItemActionContract.hpp"
#include "combat/CombatInput.hpp"

namespace tft::items {

// Data-driven: recipes and stats come from the active set's catalog. The engine
// deliberately does not hard-code a TFT set whose recipes can change.
struct ItemDefinition {
    std::string id;
    std::string name;
    std::array<std::string, 2> recipe_components{};
    double attack_damage{0.0};
    double attack_speed{0.0};
    double ability_power{0.0};
    double critical_strike_chance{0.0};
    double critical_strike_damage{0.0};
    double max_health{0.0};
    double armor{0.0};
    double magic_resist{0.0};
    double mana{0.0};
    double omnivamp{0.0};
    double damage_amplification{0.0};
    double damage_reduction{0.0};
    double carry_weight{0.0};
    double tank_weight{0.0};
    double support_weight{0.0};
    double utility_weight{0.0};
    std::string grants_trait;
    int granted_trait_active_count{1};
    std::vector<CombatEffectDefinition> combat_effects;
    std::vector<std::string> deferred_stats;
    // Appended to preserve existing aggregate initializers.
    // Player-scope items must not be attached to a champion until their
    // player-level effect is modeled by the lobby.
    bool unit_equipable{true};
    // Explicitly asserted by the active-set catalog loader. An empty effect
    // list is not evidence that the item has no combat passive.
    bool combat_effects_complete{false};
};

struct UnitProfile {
    std::string uuid;
    int star{1};
    int role{3}; // 0 tank, 1 carry, 2 support, 3 fighter, 4 assassin
    bool frontline{false};
    bool backline{false};
    double attack_damage{0.0};
    double attack_speed{0.0};
    double ability_power{0.0};
    double max_health{0.0};
    double armor{0.0};
    double magic_resist{0.0};
    double composition_fit{0.0}; // normalized [0,1]
    std::vector<std::string> traits;
    std::vector<std::string> preferred_traits;
};

struct ItemActionResult {
    bool success{false};
    std::string reason;
};

// An anvil is a deferred reward: the lobby grants a set of choices, and the
// policy must select exactly one option before normal planning actions resume.
enum class ItemAnvilKind : std::uint8_t {
    COMPONENT = 0,
    COMPLETED_ITEM = 1
};

struct ItemAnvil {
    ItemAnvilKind kind{ItemAnvilKind::COMPONENT};
    std::vector<std::string> options;
    std::uint64_t sequence{0};
};
struct RetiredEquippedItem { std::string unit_uuid; std::string catalog_id; };
struct ItemRetirementSnapshot {
    bool retired{false};
    std::vector<std::string> components;
    std::vector<std::string> inventory;
    std::vector<RetiredEquippedItem> equipped;
    std::vector<ItemAnvil> pending_anvils;
};

struct ItemMetrics {
    std::uint64_t components_collected{0};
    std::uint64_t crafts{0};
    std::uint64_t equips{0};
    std::uint64_t invalid_actions{0};
    std::uint64_t items_left_unused{0};
    std::uint64_t anvils_received{0};
    std::uint64_t anvil_choices{0};
};

class ItemEngine {
public:
    static constexpr std::size_t kMaxItemsPerUnit = 3;

    struct Snapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::vector<std::string> components;
        std::vector<std::string> inventory;
        std::unordered_map<std::string, std::vector<std::string>> equipped;
        ItemMetrics metrics{};
        std::vector<ItemAnvil> anvils;
        std::uint64_t next_anvil_sequence{0};
        ItemRetirementSnapshot retirement{};
    };

    [[nodiscard]] Snapshot capture_snapshot() const {
        return Snapshot{Snapshot::kVersion, components_, inventory_, equipped_,
                        metrics_, anvils_, next_anvil_sequence_, retirement_};
    }

    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const noexcept {
        if (snapshot.version != Snapshot::kVersion) return false;
        const auto valid_components = [this](const std::vector<std::string>& values) {
            return std::all_of(values.begin(), values.end(), [this](const auto& id) {
                return component_ids_.contains(id);
            });
        };
        const auto valid_inventory = [this](const std::vector<std::string>& values) {
            return std::all_of(values.begin(), values.end(), [this](const auto& id) {
                const auto* definition = find(id);
                return definition && definition->unit_equipable;
            });
        };
        const auto valid_anvils = [this, &valid_inventory](
            const std::vector<ItemAnvil>& anvils, std::uint64_t next_sequence) {
            std::unordered_set<std::uint64_t> sequences;
            for (const auto& anvil : anvils) {
                if ((anvil.kind != ItemAnvilKind::COMPONENT &&
                     anvil.kind != ItemAnvilKind::COMPLETED_ITEM) ||
                    anvil.sequence == 0 || anvil.sequence >= next_sequence ||
                    !sequences.insert(anvil.sequence).second ||
                    anvil.options.empty() || anvil.options.size() > 9U) return false;
                std::unordered_set<std::string> seen;
                for (const auto& option : anvil.options) {
                    const bool known = anvil.kind == ItemAnvilKind::COMPONENT
                        ? component_ids_.contains(option)
                        : (find(option) && find(option)->unit_equipable);
                    if (!known || !seen.insert(option).second) return false;
                }
            }
            return true;
        };
        if (!valid_components(snapshot.components) ||
            !valid_inventory(snapshot.inventory) ||
            !valid_anvils(snapshot.anvils, snapshot.next_anvil_sequence)) return false;
        for (const auto& [uuid, item_ids] : snapshot.equipped) {
            if (uuid.empty() || item_ids.size() > kMaxItemsPerUnit ||
                !valid_inventory(item_ids)) return false;
        }
        if (snapshot.retirement.retired) {
            if (!snapshot.components.empty() || !snapshot.inventory.empty() ||
                !snapshot.equipped.empty() || !snapshot.anvils.empty()) return false;
            if (!valid_components(snapshot.retirement.components) ||
                !valid_inventory(snapshot.retirement.inventory) ||
                !valid_anvils(snapshot.retirement.pending_anvils,
                              snapshot.next_anvil_sequence)) return false;
            for (const auto& retired : snapshot.retirement.equipped) {
                if (retired.unit_uuid.empty() || !find(retired.catalog_id) ||
                    !find(retired.catalog_id)->unit_equipable) return false;
            }
        } else if (!snapshot.retirement.components.empty() ||
                   !snapshot.retirement.inventory.empty() ||
                   !snapshot.retirement.equipped.empty() ||
                   !snapshot.retirement.pending_anvils.empty()) {
            return false;
        }
        return true;
    }

    bool restore_snapshot(const Snapshot& snapshot) {
        if (!validate_snapshot(snapshot)) return false;
        auto components = snapshot.components;
        auto inventory = snapshot.inventory;
        auto equipped = snapshot.equipped;
        auto anvils = snapshot.anvils;
        auto retirement = snapshot.retirement;
        components_.swap(components);
        inventory_.swap(inventory);
        equipped_.swap(equipped);
        anvils_.swap(anvils);
        metrics_ = snapshot.metrics;
        next_anvil_sequence_ = snapshot.next_anvil_sequence;
        retirement_ = std::move(retirement);
        return true;
    }

    explicit ItemEngine(std::vector<ItemDefinition> catalog,
                        std::vector<std::string> component_ids = {})
        : catalog_(std::move(catalog)) {
        index_.reserve(catalog_.size());
        recipes_.reserve(catalog_.size());
        component_ids_.reserve(component_ids.size() + catalog_.size() * 2U);
        for (const auto& component_id : component_ids) {
            if (component_id.empty() || !component_ids_.insert(component_id).second) {
                throw std::invalid_argument("Item catalog has an empty or duplicate component id");
            }
        }
        for (std::size_t i = 0; i < catalog_.size(); ++i) {
            const auto& item = catalog_[i];
            if (item.id.empty() || index_.contains(item.id)) {
                throw std::invalid_argument("Item catalog has an empty or duplicate id");
            }
            index_.emplace(item.id, i);
            const auto& a = item.recipe_components[0];
            const auto& b = item.recipe_components[1];
            if (!a.empty() && !b.empty()) {
                component_ids_.insert(a);
                component_ids_.insert(b);
                const auto key = recipe_key(a, b);
                if (recipes_.contains(key))
                    throw std::invalid_argument("Item catalog has duplicate component recipe");
                recipes_.emplace(key, item.id);
            }
        }
    }

    void reset() {
        components_.clear();
        inventory_.clear();
        equipped_.clear();
        anvils_.clear();
        retirement_ = {};
        metrics_ = {};
    }

    bool retire_all_owned_state() {
        if (retirement_.retired) return false;
        retirement_.retired = true;
        retirement_.components = components_;
        retirement_.inventory = inventory_;
        for (const auto& [unit_uuid, item_ids] : equipped_)
            for (const auto& item_id : item_ids)
                retirement_.equipped.push_back({unit_uuid, item_id});
        std::sort(retirement_.equipped.begin(), retirement_.equipped.end(),
            [](const RetiredEquippedItem& lhs, const RetiredEquippedItem& rhs) {
                if (lhs.unit_uuid != rhs.unit_uuid) return lhs.unit_uuid < rhs.unit_uuid;
                return lhs.catalog_id < rhs.catalog_id;
            });
        retirement_.pending_anvils = anvils_;
        components_.clear();
        inventory_.clear();
        equipped_.clear();
        anvils_.clear();
        return true;
    }
    [[nodiscard]] bool ownership_retired() const noexcept { return retirement_.retired; }
    [[nodiscard]] const ItemRetirementSnapshot& retirement_snapshot() const noexcept { return retirement_; }

    bool grant_component_anvil(std::vector<std::string> options) {
        return grant_anvil(ItemAnvilKind::COMPONENT, std::move(options));
    }

    bool grant_completed_item_anvil(std::vector<std::string> options) {
        return grant_anvil(ItemAnvilKind::COMPLETED_ITEM, std::move(options));
    }

    [[nodiscard]] const ItemAnvil* pending_anvil() const noexcept {
        return anvils_.empty() ? nullptr : &anvils_.front();
    }

    [[nodiscard]] bool has_pending_anvil() const noexcept {
        return !anvils_.empty();
    }

    // The selection is atomic: exactly one offered ID is added to inventory,
    // and the active anvil is consumed only after the grant succeeds.
    bool choose_anvil_option(std::size_t option_index) {
        if (retirement_.retired || anvils_.empty() || option_index >= anvils_.front().options.size()) {
            ++metrics_.invalid_actions;
            return false;
        }
        // The grant methods do not mutate the anvil queue, so avoid copying
        // the complete options vector for every policy choice.
        const auto& anvil = anvils_.front();
        const auto& selected = anvil.options[option_index];
        const bool granted = anvil.kind == ItemAnvilKind::COMPONENT
            ? add_component(selected)
            : add_completed_item(selected);
        if (!granted) return false;
        anvils_.erase(anvils_.begin());
        ++metrics_.anvil_choices;
        return true;
    }

    bool add_component(const std::string& component_id) {
        if (retirement_.retired || component_id.empty() || !component_ids_.contains(component_id)) {
            ++metrics_.invalid_actions;
            return false;
        }
        components_.push_back(component_id);
        ++metrics_.components_collected;
        return true;
    }

    // Called by game loot/armory events, never by the policy action decoder.
    bool add_completed_item(const std::string& item_id) {
        if (retirement_.retired) { ++metrics_.invalid_actions; return false; }
        const auto* definition = find(item_id);
        if (!definition || !definition->unit_equipable) {
            ++metrics_.invalid_actions;
            return false;
        }
        inventory_.push_back(item_id);
        return true;
    }

    [[nodiscard]] bool can_craft(const std::string& first,
                                const std::string& second) const {
        if (retirement_.retired) return false;
        const auto recipe = craftable_item(first, second);
        const auto* definition = recipe ? find(*recipe) : nullptr;
        if (!definition || !definition->unit_equipable) return false;
        const auto count = [this](const std::string& id) {
            return static_cast<std::size_t>(std::count(
                components_.begin(), components_.end(), id));
        };
        if (first == second) return count(first) >= 2U;
        return count(first) >= 1U && count(second) >= 1U;
    }

    [[nodiscard]] bool can_equip(const std::string& item_id,
                                const std::string& unit_uuid) const {
        if (retirement_.retired) return false;
        const auto* definition = find(item_id);
        return definition && definition->unit_equipable &&
            !unit_uuid.empty() && has_item(item_id) &&
            equipped(unit_uuid).size() < kMaxItemsPerUnit;
    }

    // Returns the crafted item id; neither component is consumed on failure.
    std::optional<std::string> craft(const std::string& first, const std::string& second) {
        if (retirement_.retired || first.empty() || second.empty()) {
            ++metrics_.invalid_actions;
            return std::nullopt;
        }
        const auto recipe = recipes_.find(recipe_key(first, second));
        if (recipe == recipes_.end()) {
            ++metrics_.invalid_actions;
            return std::nullopt;
        }
        const auto* crafted_definition = find(recipe->second);
        if (!crafted_definition || !crafted_definition->unit_equipable) {
            ++metrics_.invalid_actions;
            return std::nullopt;
        }
        const auto a = std::find(components_.begin(), components_.end(), first);
        if (a == components_.end()) {
            ++metrics_.invalid_actions;
            return std::nullopt;
        }
        // Find the second component by index; this also handles recipes
        // that legitimately consume two copies of the same component.
        const auto first_index = static_cast<std::size_t>(std::distance(components_.begin(), a));
        std::optional<std::size_t> second_index;
        for (std::size_t i = 0; i < components_.size(); ++i) {
            if (i != first_index && components_[i] == second) {
                second_index = i;
                break;
            }
        }
        if (!second_index) {
            ++metrics_.invalid_actions;
            return std::nullopt;
        }
        const auto high = std::max(first_index, *second_index);
        const auto low = std::min(first_index, *second_index);
        components_.erase(components_.begin() + static_cast<std::ptrdiff_t>(high));
        components_.erase(components_.begin() + static_cast<std::ptrdiff_t>(low));
        inventory_.push_back(recipe->second);
        ++metrics_.crafts;
        return recipe->second;
    }

    bool equip(const std::string& item_id, const UnitProfile& target) {
        if (retirement_.retired) { ++metrics_.invalid_actions; return false; }
        const auto target_items = equipped_.find(target.uuid);
        const std::size_t target_count = target_items == equipped_.end()
            ? 0U : target_items->second.size();
        const auto* definition = find(item_id);
        if (!definition || !definition->unit_equipable ||
            !has_item(item_id) || target.uuid.empty() ||
            target_count >= kMaxItemsPerUnit) {
            ++metrics_.invalid_actions;
            return false;
        }
        const auto inventory_item = std::find(inventory_.begin(), inventory_.end(), item_id);
        if (inventory_item == inventory_.end()) {
            ++metrics_.invalid_actions;
            return false;
        }
        inventory_.erase(inventory_item);
        equipped_[target.uuid].push_back(item_id);
        ++metrics_.equips;
        return true;
    }

    // Detach a unit's equipment back into the player's bag. The operation
    // preserves every item copy and removes the unit UUID as an equipment owner.
    // It is used by sale/merge lifecycle transitions, not by policy actions.
    bool return_equipped_to_inventory(const std::string& unit_uuid) {
        if (retirement_.retired || unit_uuid.empty()) return false;
        const auto it = equipped_.find(unit_uuid);
        if (it == equipped_.end()) return true;
        inventory_.insert(inventory_.end(), it->second.begin(), it->second.end());
        equipped_.erase(it);
        return true;
    }

    // Preserve equipment when three equal copies merge into a higher-star unit.
    // Up to three items stay on the upgraded unit; overflow is returned to the
    // shared inventory instead of being silently lost or blocking the purchase.
    bool transfer_equipped_on_merge(const std::string& from_uuid,
                                    const std::string& to_uuid) {
        if (retirement_.retired || from_uuid.empty() || to_uuid.empty() || from_uuid == to_uuid) return false;
        const auto source = equipped_.find(from_uuid);
        if (source == equipped_.end()) return true;
        const auto transferred = source->second;
        equipped_.erase(source);
        auto& target = equipped_[to_uuid];
        for (const auto& item_id : transferred) {
            if (target.size() < kMaxItemsPerUnit) target.push_back(item_id);
            else inventory_.push_back(item_id);
        }
        return true;
    }

    [[nodiscard]] const std::vector<std::string>& components() const noexcept {
        return components_;
    }
    [[nodiscard]] const std::vector<std::string>& inventory() const noexcept {
        return inventory_;
    }
    [[nodiscard]] const std::vector<std::string>& equipped(const std::string& uuid) const noexcept {
        static const std::vector<std::string> empty;
        const auto it = equipped_.find(uuid);
        return it == equipped_.end() ? empty : it->second;
    }
    [[nodiscard]] const ItemMetrics& metrics() const noexcept { return metrics_; }
    [[nodiscard]] const ItemDefinition* find(const std::string& id) const noexcept {
        const auto it = index_.find(id);
        return it == index_.end() ? nullptr : &catalog_[it->second];
    }
    [[nodiscard]] std::optional<std::string> craftable_item(
        const std::string& first, const std::string& second) const {
        const auto it = recipes_.find(recipe_key(first, second));
        if (it == recipes_.end()) return std::nullopt;
        return it->second;
    }

    // Score only effects that CombatEngine currently interprets. This keeps
    // unsupported source passives from being rewarded as if they were active.
    // The score is deliberately bounded and role-aware; it is shaping, not a
    // hard target selector.
    [[nodiscard]] double item_effect_strength(
        const std::string& item_id, const UnitProfile& unit
    ) const noexcept {
        const auto* item = find(item_id);
        if (!item || unit.uuid.empty()) return 0.0;

        const auto normalize_trait = [](const std::string& value) {
            std::string normalized;
            normalized.reserve(value.size());
            for (const unsigned char ch : value) {
                if (std::isalnum(ch))
                    normalized.push_back(static_cast<char>(std::tolower(ch)));
            }
            return normalized;
        };
        double total = 0.0;
        for (const auto& effect : item->combat_effects) {
            if (effect.value <= 0.0f) continue;
            const bool team_target = effect.target == "allies" ||
                effect.target == "allies_same_row_within_1";
            // For team auras, role conditions filter allied recipients in
            // CombatEngine, not the item holder whose profile is being scored.
            if (!team_target && effect.condition == "role_tank" && unit.role != 0) continue;
            if (!team_target && effect.condition == "role_fighter" && unit.role != 3) continue;
            if (!team_target && effect.condition == "role_assassin" && unit.role != 4) continue;
            if (!team_target && effect.condition == "role_other" &&
                (unit.role == 0 || unit.role == 3 || unit.role == 4)) continue;
            // The profile has trait identities but not live lobby trait counts.
            // Do not reward a threshold-gated passive without enough information.
            if (effect.condition == "trait_count_at_least") continue;
            if (effect.condition == "has_trait") {
                const auto separator = effect.condition_trait.find_last_of('_');
                const auto suffix = separator == std::string::npos
                    ? effect.condition_trait
                    : effect.condition_trait.substr(separator + 1);
                const auto full_key = normalize_trait(effect.condition_trait);
                const auto suffix_key = normalize_trait(suffix);
                const bool has_condition_trait = std::any_of(
                    unit.traits.begin(), unit.traits.end(),
                    [&](const std::string& trait) {
                        const auto key = normalize_trait(trait);
                        return key == full_key || key == suffix_key;
                    });
                if (!has_condition_trait) continue;
            }

            double semantic_weight = 0.0;
            if (effect.operation == "add_stat") {
                if (effect.stat == "attack_damage" ||
                    effect.stat == "attack_speed" ||
                    effect.stat == "ability_power") {
                    semantic_weight = 0.30;
                } else if (effect.stat == "armor" ||
                           effect.stat == "magic_resist" ||
                           effect.stat == "max_hp" ||
                           effect.stat == "damage_reduction") {
                    semantic_weight = 0.30;
                } else if (effect.stat == "omnivamp" ||
                           effect.stat == "damage_amplification") {
                    semantic_weight = 0.28;
                }
            } else if (effect.operation == "bonus_damage") {
                semantic_weight = 0.34;
            } else if (effect.operation == "heal_max_hp_pct") {
                semantic_weight = 0.30;
            } else if (effect.operation == "mana_regen") {
                semantic_weight = 0.24;
            } else if (effect.operation == "grant_charges") {
                semantic_weight = 0.18;
            }
            if (semantic_weight <= 0.0) continue;

            const bool offensive = effect.operation == "bonus_damage" ||
                effect.stat == "attack_damage" ||
                effect.stat == "attack_speed" ||
                effect.stat == "ability_power" ||
                effect.stat == "damage_amplification";
            const bool defensive = effect.stat == "armor" ||
                effect.stat == "magic_resist" || effect.stat == "max_hp" ||
                effect.stat == "damage_reduction";
            const bool supportive = effect.operation == "heal_max_hp_pct" ||
                effect.target == "allies" ||
                effect.target == "allies_same_row_within_1";

            double role_multiplier = 0.75;
            if (supportive) role_multiplier = unit.role == 2 ? 1.0 : 0.85;
            else if (offensive) role_multiplier =
                (unit.role == 1 || unit.role == 4 || unit.backline) ? 1.0 : 0.75;
            else if (defensive) role_multiplier =
                (unit.role == 0 || unit.role == 3 || unit.frontline) ? 1.0 : 0.75;

            // Percent-of-stat effects scale with the recipient's relevant stat;
            // fixed-value effects use a bounded magnitude factor.
            double magnitude = std::clamp(static_cast<double>(effect.value), 0.0, 1.0);
            if (effect.percent_of_stat) magnitude = std::clamp(magnitude * 2.0, 0.0, 1.0);
            if (effect.percent_of_max_health) magnitude =
                std::clamp(magnitude * 4.0, 0.0, 1.0);
            total += semantic_weight * role_multiplier * (0.5 + 0.5 * magnitude);
        }
        return std::clamp(total, 0.0, 1.0);
    }

    // Estimate marginal item value from numeric stats, supported special
    // effects, role and composition. Combat remains the source of truth.
    [[nodiscard]] double item_fit(const std::string& item_id,
                                  const UnitProfile& unit) const noexcept {
        const auto* item = find(item_id);
        if (!item || !item->unit_equipable || unit.uuid.empty()) return -1.0;
        const double effect_fit = item_effect_strength(item_id, unit);
        const double damage_fit =
            std::max(0.0, item->attack_damage) * std::max(0.0, unit.attack_damage) / 100.0 +
            std::max(0.0, item->attack_speed) * std::max(0.0, unit.attack_speed) +
            std::max(0.0, item->ability_power) * std::max(0.0, unit.ability_power) / 100.0 +
            std::max(0.0, item->critical_strike_chance) *
                std::max(0.0, unit.attack_damage) * 0.5 +
            std::max(0.0, item->critical_strike_damage) *
                std::max(0.0, unit.attack_damage) * 0.25 +
            std::max(0.0, item->damage_amplification) *
                std::max(0.0, unit.attack_damage) / 100.0 +
            std::max(0.0, item->omnivamp) *
                std::max(0.0, unit.attack_damage) / 100.0;
        const double durability_fit =
            std::max(0.0, item->max_health) * std::max(0.0, unit.max_health) / 10000.0 +
            std::max(0.0, item->armor) * std::max(0.0, unit.armor) / 100.0 +
            std::max(0.0, item->magic_resist) * std::max(0.0, unit.magic_resist) / 100.0 +
            std::max(0.0, item->damage_reduction) *
                std::max(0.0, unit.max_health) / 100.0;
        double role_fit = item->utility_weight;
        if (unit.role == 0 || unit.frontline) role_fit += item->tank_weight;
        if (unit.role == 1 || unit.role == 4 || unit.backline) role_fit += item->carry_weight;
        if (unit.role == 2) role_fit += item->support_weight;
        if (unit.role == 3) role_fit += 0.5 * (item->tank_weight + item->carry_weight);
        // A trait emblem receives meaningful value only when it advances the
        // selected composition; an already-native trait has little marginal value.
        if (!item->grants_trait.empty()) {
            const auto normalize_trait_key = [](const std::string& value) {
                std::string normalized;
                normalized.reserve(value.size());
                for (const unsigned char ch : value) {
                    if (std::isalnum(ch))
                        normalized.push_back(static_cast<char>(std::tolower(ch)));
                }
                return normalized;
            };
            const auto matches_granted_trait = [&](const std::vector<std::string>& traits) {
                const auto separator = item->grants_trait.find_last_of('_');
                const auto suffix = separator == std::string::npos
                    ? item->grants_trait : item->grants_trait.substr(separator + 1);
                const auto normalized_id = normalize_trait_key(item->grants_trait);
                const auto normalized_suffix = normalize_trait_key(suffix);
                return std::any_of(traits.begin(), traits.end(), [&](const std::string& trait) {
                    const auto normalized_trait = normalize_trait_key(trait);
                    return trait == item->grants_trait ||
                        normalized_trait == normalized_id ||
                        normalized_trait == normalized_suffix;
                });
            };
            const bool matches_plan = matches_granted_trait(unit.preferred_traits);
            const bool already_has_trait = matches_granted_trait(unit.traits);
            // Item catalogs store stable API IDs (e.g. DA_18_Blackthorn), while
            // champion/strategy traits use canonical names (e.g. Blackthorn).
            // Compare normalized API suffixes so set prefixes do not hide a match.
            if (matches_plan && !already_has_trait) {
                role_fit += 0.75 + std::clamp(unit.composition_fit, 0.0, 1.0);
            } else if (matches_plan) {
                role_fit += 0.15;
            } else if (already_has_trait) {
                role_fit += 0.05;
            }
        }
        return damage_fit + durability_fit + role_fit +
            0.25 * std::clamp(unit.composition_fit, 0.0, 1.0) +
            12.0 * effect_fit;
    }

    // Execute an item action selected by the main policy. There is no
    // item-specific WAIT or parallel heuristic action selector.
    [[nodiscard]] ItemActionResult apply_action(
        const ItemActionCommand& command,
        const std::vector<UnitProfile>& candidates) {
        const auto reject = [this](const char* reason) {
            ++metrics_.invalid_actions;
            return ItemActionResult{false, reason};
        };
        if (retirement_.retired) return reject("item_ownership_retired");
        if (!command.operation) return reject("missing_item_operation");

        const auto find_unit = [&candidates](const std::string& uuid)
            -> const UnitProfile* {
            const auto it = std::find_if(candidates.begin(), candidates.end(),
                [&uuid](const UnitProfile& unit) { return unit.uuid == uuid; });
            return it == candidates.end() ? nullptr : &*it;
        };
        const auto* target = find_unit(command.target_unit_uuid);
        if (!target || target->uuid.empty())
            return reject("invalid_item_target");
        if (equipped(target->uuid).size() >= kMaxItemsPerUnit)
            return reject("target_item_capacity_reached");

        if (*command.operation == ItemOperation::EQUIP_FROM_INVENTORY) {
            if (!find(command.item_id) || !has_item(command.item_id))
                return reject("item_not_available_in_inventory");
            if (!equip(command.item_id, *target))
                return reject("equip_transition_failed");
            return {true, {}};
        }

        if (*command.operation == ItemOperation::CRAFT_AND_EQUIP) {
            if (command.first_component_id.empty() ||
                command.second_component_id.empty())
                return reject("missing_recipe_components");
            const auto recipe = craftable_item(
                command.first_component_id, command.second_component_id);
            if (!recipe || !find(*recipe))
                return reject("unknown_item_recipe");

            const auto count_component = [this](const std::string& id) {
                return static_cast<std::size_t>(std::count(
                    components_.begin(), components_.end(), id));
            };
            const bool components_available =
                command.first_component_id == command.second_component_id
                ? count_component(command.first_component_id) >= 2U
                : count_component(command.first_component_id) >= 1U &&
                  count_component(command.second_component_id) >= 1U;
            if (!components_available)
                return reject("recipe_components_unavailable");

            const auto components_before = components_;
            const auto inventory_before = inventory_;
            const auto equipped_before = equipped_;
            const auto metrics_before = metrics_;
            const auto rollback = [this, &components_before, &inventory_before,
                                   &equipped_before, &metrics_before]() {
                components_ = components_before;
                inventory_ = inventory_before;
                equipped_ = equipped_before;
                metrics_ = metrics_before;
            };
            const auto crafted = craft(
                command.first_component_id, command.second_component_id);
            if (!crafted || *crafted != *recipe) {
                rollback();
                return reject("craft_transition_failed");
            }
            if (!equip(*crafted, *target)) {
                rollback();
                return reject("equip_transition_failed_rolled_back");
            }
            return {true, {}};
        }
        return reject("unsupported_item_operation");
    }

private:
    std::vector<ItemDefinition> catalog_;
    std::unordered_map<std::string, std::size_t> index_;
    std::unordered_set<std::string> component_ids_;
    std::unordered_map<std::string, std::string> recipes_;
    std::vector<std::string> components_;
    std::vector<std::string> inventory_;
    std::unordered_map<std::string, std::vector<std::string>> equipped_;
    ItemMetrics metrics_{};
    std::vector<ItemAnvil> anvils_;
    std::uint64_t next_anvil_sequence_{0}; // survives reset; identities are never reused
    ItemRetirementSnapshot retirement_{};

    bool grant_anvil(ItemAnvilKind kind, std::vector<std::string> options) {
        if (retirement_.retired || options.empty() || options.size() > 9U) {
            ++metrics_.invalid_actions;
            return false;
        }
        std::unordered_set<std::string> seen;
        seen.reserve(options.size());
        for (const auto& option : options) {
            const auto* completed_item = kind == ItemAnvilKind::COMPLETED_ITEM
                ? find(option) : nullptr;
            const bool known = kind == ItemAnvilKind::COMPONENT
                ? component_ids_.contains(option)
                : completed_item && completed_item->unit_equipable;
            if (option.empty() || !known || !seen.insert(option).second) {
                ++metrics_.invalid_actions;
                return false;
            }
        }
        if (next_anvil_sequence_ == std::numeric_limits<std::uint64_t>::max())
            throw std::overflow_error("Sequencia de bigorna esgotada.");
        const auto sequence = ++next_anvil_sequence_;
        anvils_.push_back(ItemAnvil{kind, std::move(options), sequence});
        ++metrics_.anvils_received;
        return true;
    }

    static std::string recipe_key(const std::string& a, const std::string& b) {
        return a < b ? a + "\x1f" + b : b + "\x1f" + a;
    }
    bool has_item(const std::string& id) const {
        return std::find(inventory_.begin(), inventory_.end(), id) != inventory_.end();
    }
};


// Engine/lobby-lifetime memoization. A UUID retains only its latest complete
// profile signature, invalidating results whenever any semantic input changes.
class ItemFitCache {
public:
    explicit ItemFitCache(const ItemEngine* engine) noexcept : engine_(engine) {}

    [[nodiscard]] bool uses(const ItemEngine* engine) const noexcept {
        return engine_ == engine;
    }

    void clear() noexcept {
        values_.clear();
    }

    // A non-zero batch ID means the caller guarantees that each UUID's profile
    // is immutable for the duration of that projection batch. Compare the full
    // profile once per UUID/batch, not once per candidate item.
    [[nodiscard]] double get(const std::string& item_id, const UnitProfile& unit,
                             std::uint64_t profile_batch_id = 0) {
        if (!engine_ || unit.uuid.empty()) return -1.0;
        auto& entry = values_[unit.uuid];
        const bool validate_profile = profile_batch_id == 0 ||
            entry.last_validated_batch != profile_batch_id;
        if (entry.initialized && validate_profile) ++profile_comparison_count_;
        if (!entry.initialized || (validate_profile && !same_profile(entry.profile, unit))) {
            entry.profile = unit;
            entry.initialized = true;
            entry.by_item.clear();
        }
        if (profile_batch_id != 0) entry.last_validated_batch = profile_batch_id;
        const auto found = entry.by_item.find(item_id);
        if (found != entry.by_item.end()) return found->second;
        const double value = engine_->item_fit(item_id, unit);
        entry.by_item.emplace(item_id, value);
        ++evaluation_count_;
        return value;
    }

    [[nodiscard]] std::size_t evaluation_count() const noexcept {
        return evaluation_count_;
    }

    // Counts full UnitProfile comparisons, independently from item-fit calls.
    // This makes the once-per-UUID/per-batch validation contract observable.
    [[nodiscard]] std::size_t profile_comparison_count() const noexcept {
        return profile_comparison_count_;
    }

private:
    struct ProfileValues {
        UnitProfile profile;
        bool initialized{false};
        std::uint64_t last_validated_batch{0};
        std::unordered_map<std::string, double> by_item;
    };

    static bool same_profile(const UnitProfile& lhs, const UnitProfile& rhs) {
        return lhs.uuid == rhs.uuid && lhs.star == rhs.star &&
            lhs.role == rhs.role && lhs.frontline == rhs.frontline &&
            lhs.backline == rhs.backline &&
            lhs.attack_damage == rhs.attack_damage &&
            lhs.attack_speed == rhs.attack_speed &&
            lhs.ability_power == rhs.ability_power &&
            lhs.max_health == rhs.max_health && lhs.armor == rhs.armor &&
            lhs.magic_resist == rhs.magic_resist &&
            lhs.composition_fit == rhs.composition_fit &&
            lhs.traits == rhs.traits &&
            lhs.preferred_traits == rhs.preferred_traits;
    }

    const ItemEngine* engine_{nullptr};
    std::unordered_map<std::string, ProfileValues> values_;
    std::size_t evaluation_count_{0};
    std::size_t profile_comparison_count_{0};
};

} // namespace tft::items
