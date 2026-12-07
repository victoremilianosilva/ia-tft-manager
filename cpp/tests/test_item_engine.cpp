#include "items/ItemEngine.hpp"
#include "items/ItemActionContract.hpp"
#include "items/CombatItemAdapter.hpp"
#include "items/ItemCatalog.hpp"
#include "items/PveLootDistribution.hpp"

#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <stdexcept>

namespace {
void require(bool condition, const char* message) {
    if (!condition) {
        std::cerr << "[FAIL] " << message << '\n';
        std::exit(EXIT_FAILURE);
    }
}
}

int main() {
    using namespace tft::items;

    ItemDefinition damage;
    damage.id = "damage_blade";
    damage.name = "Damage Blade";
    damage.recipe_components = {"sword", "bow"};
    damage.attack_damage = 10.0;
    damage.attack_speed = 0.15;
    damage.critical_strike_chance = 0.20;
    damage.omnivamp = 0.10;
    damage.damage_amplification = 0.15;
    damage.carry_weight = 1.0;

    ItemDefinition guard;
    guard.id = "guard_plate";
    guard.name = "Guard Plate";
    guard.recipe_components = {"armor", "cloak"};
    guard.max_health = 150.0;
    guard.armor = 20.0;
    guard.tank_weight = 1.0;

    ItemDefinition double_component;
    double_component.id = "double_rod";
    double_component.name = "Double Rod";
    double_component.recipe_components = {"rod", "rod"};
    double_component.ability_power = 10.0;

    std::istringstream catalog_json(R"json({
        "schema_version": 1,
        "set_id": "synthetic-test-only",
        "components": [
            {"id": "sword", "name": "Test Sword"},
            {"id": "bow", "name": "Test Bow"}
        ],
        "items": [{
            "id": "catalog_blade", "name": "Catalog Blade",
            "recipe_components": ["sword", "bow"],
            "stats": {"attack_damage": 12.0, "attack_speed": 0.15},
            "weights": {"carry": 1.0}
        }, {
            "id": "catalog_emblem", "name": "Catalog Emblem",
            "recipe_components": [],
            "stats": {}, "weights": {"utility": 1.0},
            "grants_trait": "DA_18_TestTrait",
            "granted_trait_active_count": 1,
            "combat_effects": []
        }]
    })json");
    const auto loaded_catalog = load_item_catalog(catalog_json);
    require(loaded_catalog.set_id == "synthetic-test-only" &&
            loaded_catalog.components.size() == 2 &&
            loaded_catalog.items.size() == 2 &&
            loaded_catalog.items.front().recipe_components[0] == "sword",
            "versioned external item catalog should load without hard-coded recipes");

    const auto emblem = std::find_if(loaded_catalog.items.begin(), loaded_catalog.items.end(),
        [](const ItemDefinition& item) { return item.id == "catalog_emblem"; });
    require(emblem != loaded_catalog.items.end() &&
            emblem->recipe_components[0].empty() &&
            emblem->grants_trait == "DA_18_TestTrait",
            "non-craftable trait item should load without a recipe");
    ItemEngine loaded_engine(loaded_catalog.items, {"sword", "bow"});
    require(loaded_engine.add_completed_item("catalog_emblem"),
            "non-craftable emblem should be a valid inventory item");
    UnitProfile emblem_target{"emblem-target", 1, 2, false, true,
                              30.0, 0.8, 20.0, 900.0, 30.0, 30.0, 0.8};
    require(loaded_engine.item_fit("catalog_emblem", emblem_target) > 0.0,
            "trait emblem should have strategic value despite zero numeric stats");
    auto planned_emblem_target = emblem_target;
    planned_emblem_target.preferred_traits = {"Test Trait"};
    auto unrelated_emblem_target = emblem_target;
    unrelated_emblem_target.preferred_traits = {"Other Trait"};
    auto natural_emblem_target = planned_emblem_target;
    natural_emblem_target.traits = {"Test Trait"};
    require(loaded_engine.item_fit("catalog_emblem", planned_emblem_target) >
                loaded_engine.item_fit("catalog_emblem", unrelated_emblem_target) + 0.5,
            "emblem compatibility must favor a trait selected by the current composition");
    require(loaded_engine.item_fit("catalog_emblem", planned_emblem_target) >
                loaded_engine.item_fit("catalog_emblem", natural_emblem_target),
            "an emblem should have lower marginal value on a unit that already has that trait");

    // The persistent compatibility cache reuses exact profiles and invalidates
    // when any semantic profile input (including composition traits) changes.
    ItemFitCache fit_cache(&loaded_engine);
    const double cached_plan_fit = fit_cache.get("catalog_emblem", planned_emblem_target);
    require(fit_cache.evaluation_count() == 1,
            "first profile/item pair should perform one compatibility evaluation");
    require(fit_cache.get("catalog_emblem", planned_emblem_target) == cached_plan_fit &&
            fit_cache.evaluation_count() == 1,
            "an unchanged profile should reuse its compatibility result");
    const double cached_natural_fit = fit_cache.get("catalog_emblem", natural_emblem_target);
    require(cached_natural_fit == loaded_engine.item_fit("catalog_emblem", natural_emblem_target) &&
            fit_cache.evaluation_count() == 2,
            "changing equipped traits must invalidate the cached compatibility result");
    require(cached_natural_fit < cached_plan_fit,
            "cache invalidation must preserve the changed semantic item fit");
    fit_cache.clear();
    (void)fit_cache.get("catalog_emblem", natural_emblem_target);
    require(fit_cache.evaluation_count() == 3,
            "episode cache clear must force the next compatibility evaluation");

    // Within one immutable projection batch, a UUID profile is validated once
    // even when many candidate items are queried. A new batch revalidates it.
    ItemFitCache batched_fit_cache(&loaded_engine);
    (void)batched_fit_cache.get("catalog_emblem", planned_emblem_target, 1001);
    (void)batched_fit_cache.get("catalog_blade", planned_emblem_target, 1001);
    require(batched_fit_cache.profile_comparison_count() == 0,
            "the first UUID profile in a batch must be captured without comparing it");
    (void)batched_fit_cache.get("catalog_emblem", planned_emblem_target, 1001);
    require(batched_fit_cache.profile_comparison_count() == 0,
            "a UUID profile must not be re-compared for each item in the same immutable batch");
    auto next_batch_profile = planned_emblem_target;
    next_batch_profile.preferred_traits = {"Other Trait"};
    const auto next_batch_fit = batched_fit_cache.get(
        "catalog_emblem", next_batch_profile, 1002);
    require(next_batch_fit == loaded_engine.item_fit(
                "catalog_emblem", next_batch_profile) &&
            batched_fit_cache.evaluation_count() == 3 &&
            batched_fit_cache.profile_comparison_count() == 1,
            "a new projection batch must compare the full profile once and invalidate changed UUID results");

    std::istringstream inert_catalog_json(R"json({
        "schema_version": 1,
        "set_id": "synthetic-inert-test",
        "components": [
            {"id": "sword", "name": "Test Sword"},
            {"id": "bow", "name": "Test Bow"}
        ],
        "items": [{
            "id": "inert_blade", "name": "Inert Blade",
            "recipe_components": ["sword", "bow"],
            "stats": {}, "weights": {}, "combat_effects": []
        }]
    })json");
    bool inert_catalog_rejected = false;
    try {
        (void)load_item_catalog(inert_catalog_json);
    } catch (const std::invalid_argument&) {
        inert_catalog_rejected = true;
    }
    require(inert_catalog_rejected,
            "runtime loader must reject a structurally valid but inert item catalog");

    std::istringstream unsupported_effect_catalog_json(R"json({
        "schema_version": 1,
        "set_id": "synthetic-unsupported-effect-test",
        "components": [
            {"id": "sword", "name": "Test Sword"},
            {"id": "bow", "name": "Test Bow"}
        ],
        "items": [{
            "id": "unsupported_effect_item", "name": "Unsupported Effect",
            "recipe_components": ["sword", "bow"],
            "stats": {}, "weights": {},
            "combat_effects": [{
                "trigger": "combat_start",
                "operation": "grant_shield",
                "target": "self",
                "value": 100.0
            }]
        }]
    })json");
    bool unsupported_effect_rejected = false;
    try {
        (void)load_item_catalog(unsupported_effect_catalog_json);
    } catch (const std::invalid_argument&) {
        unsupported_effect_rejected = true;
    }
    require(unsupported_effect_rejected,
            "catalog loader must reject a passive whose operation has no CombatEngine handler");

    std::istringstream mismatched_set_json(R"json({
        "schema_version": 1,
        "set_id": "Set17",
        "source_set_number": 18,
        "components": [],
        "items": []
    })json");
    bool mismatched_set_rejected = false;
    try {
        (void)load_item_catalog(mismatched_set_json);
    } catch (const std::invalid_argument&) {
        mismatched_set_rejected = true;
    }
    require(mismatched_set_rejected,
            "runtime loader must reject set_id/source_set_number mismatches");

    const auto combat_damage = to_combat_item(damage);
    require(combat_damage.api_name == "damage_blade" &&
            std::abs(combat_damage.attack_damage - 10.0f) < 0.001f &&
            std::abs(combat_damage.critical_strike_chance - 0.20f) < 0.001f &&
            std::abs(combat_damage.omnivamp - 0.10f) < 0.001f,
            "item catalog definition should map to combat item stats");

    UnitProfile carry{"carry-1", 2, 1, false, true, 80.0, 1.2, 0.0, 900.0, 30.0, 30.0, 0.9};
    UnitProfile tank{"tank-1", 2, 0, true, false, 35.0, 0.7, 0.0, 1800.0, 70.0, 60.0, 0.8};

    // Supported special passives must contribute to compatibility even when
    // the item has no flat stats. Offensive passives favor carries; defensive
    // passives favor frontline recipients.
    ItemDefinition passive_damage;
    passive_damage.id = "passive_damage";
    passive_damage.name = "Passive Damage";
    tft::CombatEffectDefinition damage_effect;
    damage_effect.trigger = "on_attack";
    damage_effect.operation = "bonus_damage";
    damage_effect.target = "self";
    damage_effect.damage_type = tft::DamageType::MAGIC;
    damage_effect.value = 0.08f;
    damage_effect.percent_of_max_health = true;
    passive_damage.combat_effects.push_back(damage_effect);

    ItemDefinition passive_guard;
    passive_guard.id = "passive_guard";
    passive_guard.name = "Passive Guard";
    tft::CombatEffectDefinition guard_effect;
    guard_effect.trigger = "combat_start";
    guard_effect.operation = "add_stat";
    guard_effect.stat = "damage_reduction";
    guard_effect.target = "self";
    guard_effect.condition = "role_tank";
    guard_effect.value = 0.10f;
    passive_guard.combat_effects.push_back(guard_effect);

    const auto combat_passive = to_combat_item(passive_damage);
    require(combat_passive.effects.size() == 1 &&
            combat_passive.effects.front().operation == "bonus_damage",
            "adapter must preserve normalized passive definitions into CombatInput");
    ItemEngine passive_engine({passive_damage, passive_guard});
    require(passive_engine.item_effect_strength("passive_damage", carry) > 0.0,
            "supported special damage passive should have a compatibility score");
    require(passive_engine.item_fit("passive_damage", carry) >
                passive_engine.item_fit("passive_damage", tank),
            "special offensive passive should favor a carry over a tank");
    require(passive_engine.item_effect_strength("passive_guard", tank) >
                passive_engine.item_effect_strength("passive_guard", carry),
            "role-conditioned defensive passive should favor its eligible tank role");
    require(passive_engine.item_effect_strength("missing_item", carry) == 0.0,
            "unknown items must not receive special-effect compatibility value");

    ItemDefinition trait_passive;
    trait_passive.id = "trait_passive";
    trait_passive.name = "Trait Passive";
    tft::CombatEffectDefinition trait_effect;
    trait_effect.trigger = "combat_start";
    trait_effect.operation = "add_stat";
    trait_effect.stat = "ability_power";
    trait_effect.target = "self";
    trait_effect.condition = "has_trait";
    trait_effect.condition_trait = "DA_18_Invoker";
    trait_effect.value = 15.0f;
    trait_passive.combat_effects.push_back(trait_effect);
    ItemEngine trait_passive_engine({trait_passive});
    auto invoker_profile = carry;
    invoker_profile.traits = {"Invoker"};
    auto unrelated_profile = carry;
    unrelated_profile.traits = {"Vanguard"};
    require(trait_passive_engine.item_effect_strength("trait_passive", invoker_profile) >
                trait_passive_engine.item_effect_strength("trait_passive", unrelated_profile),
            "trait-conditioned passives should match canonical trait suffixes");

    ItemDefinition player_scope_item;
    player_scope_item.id = "player_scope_item";
    player_scope_item.name = "Player Scope Item";
    player_scope_item.recipe_components = {"spatula", "pan"};
    player_scope_item.unit_equipable = false;
    ItemEngine player_scope_engine({player_scope_item}, {"spatula", "pan"});
    require(player_scope_engine.add_component("spatula") &&
            player_scope_engine.add_component("pan"),
            "player-scope recipe components may still be acquired");
    require(!player_scope_engine.can_craft("spatula", "pan") &&
            !player_scope_engine.craft("spatula", "pan"),
            "player-scope items must not be exposed as unit craft-and-equip actions");
    require(!player_scope_engine.add_completed_item("player_scope_item") &&
            !player_scope_engine.grant_completed_item_anvil({"player_scope_item"}),
            "player-scope items must not enter the champion equipment inventory/anvil");
    require(player_scope_engine.item_fit("player_scope_item", carry) < 0.0,
            "player-scope items must not receive unit compatibility scores");

    ItemEngine engine({damage, guard, double_component});
    {
        ItemFitCache cache(&engine);
        const double direct = engine.item_fit("damage_blade", carry);
        require(cache.get("damage_blade", carry) == direct &&
                cache.get("damage_blade", carry) == direct,
                "cached item compatibility must preserve the exact direct score");
        require(cache.evaluation_count() == 1,
                "duplicate item/unit compatibility must be evaluated only once");
        require(cache.get("damage_blade", tank) == engine.item_fit("damage_blade", tank) &&
                cache.evaluation_count() == 2,
                "cache keys must distinguish unit UUIDs");
        UnitProfile changed = carry;
        changed.attack_damage += 10.0;
        ItemFitCache next_observation(&engine);
        require(next_observation.get("damage_blade", changed) ==
                    engine.item_fit("damage_blade", changed) &&
                next_observation.evaluation_count() == 1,
                "a new observation cache must recompute against its updated profile");

        // Semantic and audit projections of one decision boundary share a
        // profile batch. The cache validates a UUID's full profile once even
        // when both projections request several item-fit values.
        ItemFitCache shared_decision_batch(&engine);
        (void)shared_decision_batch.get("damage_blade", carry, 101);
        (void)shared_decision_batch.get("guard_plate", carry, 101);
        UnitProfile changed_in_next_batch = carry;
        changed_in_next_batch.attack_damage += 10.0;
        (void)shared_decision_batch.get("damage_blade", changed_in_next_batch, 102);
        (void)shared_decision_batch.get("guard_plate", changed_in_next_batch, 102);
        require(shared_decision_batch.profile_comparison_count() == 1,
                "a shared decision batch must compare each changed UUID profile only once");
    }
    require(!engine.add_component("unknown_component"),
            "component IDs outside the loaded recipe catalog must be rejected");

    require(engine.add_component("sword"), "component should be accepted");
    require(engine.add_component("bow"), "component should be accepted");
    require(engine.components().size() == 2, "component inventory count");
    const auto crafted = engine.craft("sword", "bow");
    require(crafted && *crafted == "damage_blade", "recipe should craft the expected item");
    require(engine.components().empty(), "craft must consume exactly both components");
    require(engine.inventory().size() == 1, "crafted item should enter inventory");

    require(engine.item_fit("damage_blade", carry) > engine.item_fit("damage_blade", tank),
            "damage item should fit carry better than tank");
    require(engine.equip("damage_blade", carry), "equip from inventory");
    require(engine.inventory().empty(), "equipped item leaves inventory");
    require(engine.equipped("carry-1").size() == 1, "equipped item is tracked by unit UUID");
    require(!engine.equip("damage_blade", tank), "cannot equip an item not in inventory");


    require(engine.add_component("armor"), "armor component accepted");
    require(engine.add_component("cloak"), "cloak component accepted");
    const auto crafted_guard = engine.craft("cloak", "armor");
    require(crafted_guard && *crafted_guard == "guard_plate", "recipe order is symmetric");

    require(!engine.craft("sword", "bow"), "missing components cannot be crafted");
    require(engine.add_component("rod"), "first repeated component accepted");
    require(engine.add_component("rod"), "second repeated component accepted");
    const auto double_craft = engine.craft("rod", "rod");
    require(double_craft && *double_craft == "double_rod",
            "recipes may consume two copies of the same component");
    require(engine.metrics().crafts == 3, "craft metric");
    require(engine.metrics().equips == 1, "equip metric");
    require(engine.metrics().invalid_actions >= 2, "invalid operations are counted");

    // Item operations are commands selected by the main policy. There is
    // no item-specific WAIT or parallel heuristic decision function.
    ItemActionCommand equip_command;
    equip_command.operation = ItemOperation::EQUIP_FROM_INVENTORY;
    equip_command.item_id = "guard_plate";
    equip_command.target_unit_uuid = "tank-1";
    const auto equip_result = engine.apply_action(equip_command, {carry, tank});
    require(equip_result.success, "policy equip action should execute");
    require(engine.equipped("tank-1").size() == 1 &&
            engine.inventory().size() == 1,
            "equip action should consume exactly one inventory item");

    require(engine.add_component("sword"), "policy craft sword accepted");
    require(engine.add_component("bow"), "policy craft bow accepted");
    ItemActionCommand craft_command;
    craft_command.operation = ItemOperation::CRAFT_AND_EQUIP;
    craft_command.first_component_id = "sword";
    craft_command.second_component_id = "bow";
    craft_command.target_unit_uuid = "carry-1";
    const auto craft_result = engine.apply_action(craft_command, {carry, tank});
    require(craft_result.success, "policy craft-and-equip action should execute");
    require(engine.components().empty() &&
            engine.equipped("carry-1").size() == 2,
            "craft-and-equip should consume components and equip exactly once");

    ItemActionCommand invalid_command;
    invalid_command.target_unit_uuid = "carry-1";
    const auto invalid_result = engine.apply_action(invalid_command, {carry, tank});
    require(!invalid_result.success,
            "missing operation must be rejected rather than interpreted as WAIT");
    require(engine.metrics().crafts == 4, "craft metric");
    require(engine.metrics().equips == 3, "equip metric");
    require(engine.metrics().invalid_actions >= 2, "invalid operations are counted");

    // An anvil is a queued choice, not a random direct grant. Only the selected
    // option enters the inventory, and queued anvils are opened one at a time.
    require(engine.grant_component_anvil({"sword", "bow", "rod"}),
            "component anvil should accept unique known component options");
    const auto component_anvil_sequence = engine.pending_anvil()->sequence;
    require(engine.has_pending_anvil() &&
            engine.pending_anvil()->kind == ItemAnvilKind::COMPONENT &&
            engine.pending_anvil()->options.size() == 3,
            "component anvil should expose its three choices");
    const auto components_before_anvil_choice = engine.components().size();
    require(!engine.choose_anvil_option(3),
            "anvil choice outside the offered option range must be rejected");
    require(engine.has_pending_anvil() &&
            engine.components().size() == components_before_anvil_choice,
            "invalid choice must not consume the anvil or grant a component");
    require(engine.choose_anvil_option(1),
            "policy should be able to select one offered component");
    require(!engine.has_pending_anvil() &&
            engine.components().back() == "bow",
            "selected component is granted and the anvil is consumed exactly once");

    require(engine.grant_completed_item_anvil({"damage_blade", "guard_plate"}),
            "completed-item anvil should accept known catalog item options");
    const auto completed_anvil_sequence = engine.pending_anvil()->sequence;
    require(completed_anvil_sequence > component_anvil_sequence,
            "anvil sequence should advance for each accepted choice set");
    require(engine.choose_anvil_option(0),
            "policy should select one completed item from the anvil");
    require(engine.inventory().back() == "damage_blade" &&
            !engine.has_pending_anvil(),
            "completed-item choice grants only the selected catalog item");
    require(engine.metrics().anvils_received == 2 &&
            engine.metrics().anvil_choices == 2,
            "anvil grant/choice metrics should count exactly once per transition");

    require(!engine.grant_component_anvil({"sword", "sword"}),
            "anvil must not present duplicate options");
    ItemEngine reset_identity_engine({damage, guard});
    require(reset_identity_engine.grant_component_anvil({"sword", "bow"}),
            "initial identity fixture anvil should be accepted");
    const auto before_reset_sequence = reset_identity_engine.pending_anvil()->sequence;
    reset_identity_engine.reset();
    require(reset_identity_engine.grant_component_anvil({"sword", "bow"}),
            "new anvil after reset should be accepted");
    require(reset_identity_engine.pending_anvil()->sequence > before_reset_sequence,
            "anvil sequence must not be reused across ItemEngine reset");

    // Elimination retires ownership without transferring copies to another owner.
    ItemEngine retirement_engine({damage, guard}, {"sword", "bow"});
    UnitProfile retirement_target{"retired-unit", 1, 1, false, true,
                                  80.0, 1.2, 0.0, 900.0, 30.0, 30.0, 0.9};
    require(retirement_engine.add_component("sword") &&
            retirement_engine.add_component("sword") &&
            retirement_engine.add_completed_item("damage_blade") &&
            retirement_engine.add_completed_item("guard_plate") &&
            retirement_engine.equip("guard_plate", retirement_target),
            "retirement fixture should contain loose components, inventory and equipment");
    require(retirement_engine.grant_component_anvil({"sword", "bow"}),
            "retirement fixture should contain a pending anvil choice");
    const auto retired_anvil_sequence = retirement_engine.pending_anvil()->sequence;
    require(retirement_engine.retire_all_owned_state(),
            "first terminal retirement should capture and clear ownership");
    const auto& retirement = retirement_engine.retirement_snapshot();
    require(retirement.retired && retirement.components.size() == 2 &&
            retirement.inventory.size() == 1 && retirement.equipped.size() == 1,
            "terminal summary should preserve component, inventory and equipped multiplicity");
    require(retirement.equipped.front().unit_uuid == "retired-unit" &&
            retirement.equipped.front().catalog_id == "guard_plate",
            "retired equipment should retain unit ownership provenance");
    require(retirement.pending_anvils.size() == 1 &&
            retirement.pending_anvils.front().sequence == retired_anvil_sequence,
            "terminal summary should preserve pending anvil identity separately from owned items");
    require(retirement_engine.components().empty() &&
            retirement_engine.inventory().empty() &&
            retirement_engine.equipped("retired-unit").empty() &&
            !retirement_engine.has_pending_anvil(),
            "retirement must remove every live ownership reference");
    require(!retirement_engine.add_component("bow") &&
            !retirement_engine.add_completed_item("damage_blade") &&
            !retirement_engine.grant_component_anvil({"sword", "bow"}),
            "retired ownership must reject new item grants and choice sets");
    require(!retirement_engine.retire_all_owned_state(),
            "repeated retirement must not duplicate terminal evidence");
    retirement_engine.reset();
    require(!retirement_engine.ownership_retired() &&
            retirement_engine.retirement_snapshot().components.empty() &&
            retirement_engine.add_component("bow"),
            "episode reset should clear terminal evidence and reopen ownership");

    // Auto-merge lifecycle: equipment moves to the upgraded unit; if the
    // three-slot cap is reached, overflow returns to the bag instead of vanishing.
    ItemEngine merge_engine({damage, guard});
    UnitProfile merge_target{"merge-target", 2, 1, false, true, 80.0, 1.2, 0.0, 900.0, 30.0, 30.0, 0.9};
    UnitProfile merge_source_a{"merge-source-a", 1, 0, true, false, 35.0, 0.7, 0.0, 1800.0, 70.0, 60.0, 0.8};
    UnitProfile merge_source_b{"merge-source-b", 1, 0, true, false, 35.0, 0.7, 0.0, 1800.0, 70.0, 60.0, 0.8};
    for (const auto* id : {"damage_blade", "damage_blade", "guard_plate", "damage_blade"}) {
        require(merge_engine.add_completed_item(id), "merge fixture item enters inventory");
    }
    require(merge_engine.equip("damage_blade", merge_target), "equip first target item");
    require(merge_engine.equip("damage_blade", merge_target), "equip second target item");
    require(merge_engine.equip("guard_plate", merge_source_a), "equip first consumed copy");
    require(merge_engine.equip("damage_blade", merge_source_b), "equip second consumed copy");
    require(merge_engine.transfer_equipped_on_merge("merge-source-a", "merge-target"),
            "first consumed unit transfers equipment");
    require(merge_engine.transfer_equipped_on_merge("merge-source-b", "merge-target"),
            "second consumed unit transfers equipment");
    require(merge_engine.equipped("merge-target").size() == ItemEngine::kMaxItemsPerUnit,
            "upgraded unit keeps at most three equipped items");
    require(merge_engine.equipped("merge-source-a").empty() &&
            merge_engine.equipped("merge-source-b").empty(),
            "consumed unit UUIDs no longer own equipment");
    require(merge_engine.inventory().size() == 1 &&
            merge_engine.inventory().front() == "damage_blade",
            "overflow item returns to inventory rather than being lost");

    // Phase 1 contract: repeated component IDs represent separate copies,
    // and equipment is keyed by unit-instance UUID rather than champion ID.
    tft::items::ItemPlayerState item_state;
    item_state.components = {"sword", "sword"};
    item_state.inventory = {"damage_blade"};
    item_state.equipped_by_unit_uuid["unit-copy-a"] = {"damage_blade"};
    item_state.equipped_by_unit_uuid["unit-copy-b"] = {};
    require(item_state.components.size() == 2 &&
            item_state.components[0] == item_state.components[1],
            "item state must preserve duplicate component copies");
    require(item_state.equipped_by_unit_uuid["unit-copy-a"].size() == 1 &&
            item_state.equipped_by_unit_uuid["unit-copy-b"].empty(),
            "equipment must be tracked independently for each unit UUID");
    tft::items::ItemActionCommand item_command;
    item_command.operation = tft::items::ItemOperation::EQUIP_FROM_INVENTORY;
    item_command.item_id = "damage_blade";
    item_command.target_unit_uuid = "unit-copy-b";
    require(item_command.operation.has_value() &&
            *item_command.operation == tft::items::ItemOperation::EQUIP_FROM_INVENTORY &&
            item_command.target_unit_uuid == "unit-copy-b",
            "semantic equip command must identify the target unit instance");

    // Selling/removing a unit must return every equipped item to the bag,
    // after which any of those copies can be equipped on another unit.
    const auto inventory_before_release = engine.inventory().size();
    const auto carry_equipped_before_release = engine.equipped("carry-1").size();
    require(carry_equipped_before_release == 2,
            "fixture should have two equipped items before unit sale");
    require(engine.return_equipped_to_inventory("carry-1"),
            "selling an equipped unit should release its items into inventory");
    require(engine.equipped("carry-1").empty(),
            "sold unit must no longer own equipped items");
    require(engine.inventory().size() ==
                inventory_before_release + carry_equipped_before_release,
            "sale must return every equipped item exactly once");
    require(engine.equip("damage_blade", tank),
            "returned item must be equippable on another unit");
    require(engine.equipped("tank-1").size() == 2,
            "new target should own the re-equipped item");
    require(engine.inventory().size() ==
                inventory_before_release + carry_equipped_before_release - 1,
            "re-equipping consumes exactly one returned item");

    // Set 18 PvE loot tables: weighted direct component rewards preserve the
    // published per-stage component averages without creating orb drops; the
    // personal pool removes each drawn component until the next stage refresh.
    {
        std::mt19937_64 rng(180018ULL);
        constexpr std::size_t samples = 50000;
        const auto average_components = [&](unsigned stage) {
            std::mt19937_64 sample_rng(180000ULL + stage);
            std::uint64_t total = 0;
            for (std::size_t i = 0; i < samples; ++i)
                total += roll_set18_pve_loot(stage, sample_rng).components;
            return static_cast<double>(total) / static_cast<double>(samples);
        };
        require(std::abs(average_components(1) - 3.0) < 0.12,
                "Set 18 stage 1 loot should average about three components");
        require(std::abs(average_components(2) - 2.4) < 0.10,
                "Set 18 stage 2 loot should average about 2.4 components");
        require(std::abs(average_components(3) - 3.5) < 0.12,
                "Set 18 stage 3 loot should average about 3.5 components");
        require(std::abs(average_components(4) - 3.1) < 0.12,
                "Set 18 stage 4 loot should average about 3.1 components");

        const std::vector<std::string> basic_components{
            "sword", "bow", "rod", "tear", "belt", "chain", "cloak", "glove"
        };
        Set18ComponentPool pool;
        pool.initialize(basic_components);
        std::vector<std::string> first_stage_draws;
        for (int i = 0; i < 5; ++i) first_stage_draws.push_back(pool.draw(rng));
        std::sort(first_stage_draws.begin(), first_stage_draws.end());
        require(std::adjacent_find(first_stage_draws.begin(), first_stage_draws.end()) ==
                    first_stage_draws.end(),
                "Set 18 stage 1 pool must not drop the same basic component twice");
        require(pool.remaining() == 3,
                "Set 18 component pool must retain undropped components");
        pool.add_stage_refresh(basic_components);
        require(pool.remaining() == 11,
                "Set 18 must add one of each component before stages 2, 3 and 4");
        const auto pve_snapshot = pool.capture_snapshot();
        const auto rng_snapshot = rng;
        const auto next_draw = pool.draw(rng);
        require(pool.restore_snapshot(pve_snapshot),
                "PvE component pool should restore its exact remaining sequence");
        rng = rng_snapshot;
        require(pool.draw(rng) == next_draw,
                "PvE component pool restore should reproduce the next selected component");
        auto invalid_pve_snapshot = pve_snapshot;
        invalid_pve_snapshot.version = 99;
        require(!pool.restore_snapshot(invalid_pve_snapshot),
                "PvE component pool must reject unsupported snapshot versions");
        for (unsigned stage = 1; stage <= 4; ++stage)
            require(!set18_pve_loot_table(stage).empty(),
                    "each Set 18 PvE stage must have a loot distribution table");
        bool later_stage_rejected = false;
        try { (void)set18_pve_loot_table(5); }
        catch (const std::out_of_range&) { later_stage_rejected = true; }
        require(later_stage_rejected,
                "random component loot tables must stop after stage 4");
    }

    std::cout << "[PASS] Item inventory, recipes, equip, and decision tests.\n";
    return EXIT_SUCCESS;
}
