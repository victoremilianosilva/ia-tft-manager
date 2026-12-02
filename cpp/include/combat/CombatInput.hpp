#pragma once

#include <cstdint>
#include <string>
#include <vector>


namespace tft
{

// ============================================================
// Enumerations
// ============================================================

enum class CombatContext : std::uint8_t
{
    PVP = 0,
    PVE = 1
};


enum class UnitTeam : std::uint8_t
{
    PLAYER_A = 0,
    PLAYER_B = 1
};


enum class UnitRole : std::uint8_t
{
    TANK = 0,
    CARRY = 1,
    SUPPORT = 2,
    FIGHTER = 3,
    ASSASSIN = 4
};


enum class DamageType : std::uint8_t
{
    PHYSICAL = 0,
    MAGIC = 1,
    TRUE_DAMAGE = 2
};


enum class AbilityTargetType : std::uint8_t
{
    SELF = 0,
    ALLY = 1,
    ALL_ALLIES = 2,
    ENEMY = 3,
    ALL_ENEMIES = 4,
    AREA = 5,
    RANDOM_ENEMY = 6,
    LOWEST_HP_ENEMY = 7,
    HIGHEST_HP_ENEMY = 8
};


// ============================================================
// Position
// ============================================================

struct CombatPosition
{
    int x = 0;
    int y = 0;
};


// ============================================================
// Data-driven combat effects
// ============================================================

// Effect definitions are supplied by the set catalog/adapter. The engine
// interprets these stable operations instead of branching on item API names.
struct CombatEffectDefinition
{
    std::string trigger;       // combat_start, on_attack, on_kill, after_delay, while_hp_below, on_ally_shield
    std::string operation;     // add_stat, bonus_damage, heal_max_hp_pct, grant_charges, mana_regen
    std::string stat;          // attack_damage, attack_speed, ability_power, armor, magic_resist, omnivamp, damage_amplification, damage_reduction, max_hp
    std::string target;        // self, allies, enemies, lowest_health_ally
    std::string condition;     // empty, role_tank, role_fighter, role_assassin, role_other, has_trait
    std::string condition_trait;
    std::string stack_key;
    DamageType damage_type = DamageType::MAGIC;
    float value = 0.0f;
    float duration = 0.0f;
    float interval = 0.0f;
    float delay = 0.0f;
    float health_threshold = 0.0f;
    float critical_value = 0.0f;
    float max_amount = 0.0f;
    int max_stacks = 0;
    int min_trait_count = 0;
    bool percent_of_max_health = false;
    bool percent_of_stat = false;
    // Divide team-wide per-source contributions by the active trait count.
    bool scale_by_active_trait_count = false;
    // Periodic stat changes may scale from a captured base stat (e.g. attack speed).
    bool scale_by_base_stat = false;
};

// ============================================================
// Item
// ============================================================

struct CombatItem
{
    int id = -1;

    std::string api_name;
    std::string name;

    // Bônus aditivos normalizados pelo adaptador de catálogo. Campos de
    // porcentagem usam frações (0.15 = +15%); valores brutos do set devem
    // ser convertidos antes de chegar à simulação.
    float attack_damage = 0.0f;
    float ability_power = 0.0f;
    float attack_speed = 0.0f;
    float critical_strike_chance = 0.0f;
    float critical_strike_damage = 0.0f;

    float health = 0.0f;
    float armor = 0.0f;
    float magic_resist = 0.0f;
    float mana = 0.0f;

    float omnivamp = 0.0f;
    float damage_amplification = 0.0f;
    float damage_reduction = 0.0f;

    bool is_temporary = false;

    // Data-driven emblem and unique-passive metadata.
    std::string grants_trait;
    int granted_trait_active_count = 1;
    std::vector<CombatEffectDefinition> effects;
    bool effects_complete{false};
};


// ============================================================
// Trait
// ============================================================

struct CombatTrait
{
    int id = -1;

    std::string api_name;
    std::string name;

    int active_count = 0;
    int tier = 0;

    bool active = false;

    std::vector<CombatEffectDefinition> effects;
    bool effects_complete{false};
};


// ============================================================
// Ability
// ============================================================

struct CombatAbilityVariable {
    std::string name;
    std::vector<double> values;
};

struct CombatAbility
{
    int id = -1;

    std::string api_name;
    std::string name;
    std::string description;
    std::vector<CombatAbilityVariable> variables;
    // True only when every simulator-relevant field is populated from an
    // authoritative adapter; a name/description alone is not complete.
    bool metadata_complete{false};

    float mana_cost = 0.0f;
    float initial_mana = 0.0f;

    AbilityTargetType target_type =
        AbilityTargetType::ENEMY;

    DamageType damage_type =
        DamageType::MAGIC;

    float base_damage = 0.0f;
    float base_healing = 0.0f;

    float shield_amount = 0.0f;

    float ability_power_ratio = 0.0f;
    float attack_damage_ratio = 0.0f;

    float area_radius = 0.0f;

    float duration = 0.0f;

    bool has_damage = false;
    bool has_healing = false;
    bool has_shield = false;
    bool has_buff = false;
    bool has_debuff = false;
    bool has_area_effect = false;
};


// ============================================================
// Unit
// ============================================================

struct CombatInputProvenance {
    std::string identity{"unavailable"};
    std::string star{"unavailable"};
    std::string position{"unavailable"};
    std::string hp{"unavailable"};
    std::string max_hp{"unavailable"};
    std::string attack_damage{"unavailable"};
    std::string attack_speed{"unavailable"};
    std::string attack_range{"unavailable"};
    std::string armor{"unavailable"};
    std::string magic_resist{"unavailable"};
    std::string mana{"unavailable"};
    std::string max_mana{"unavailable"};
    std::string ability_power{"unavailable"};
    std::string critical_strike_chance{"unavailable"};
    std::string critical_strike_damage{"unavailable"};
    std::string damage_amplification{"unavailable"};
    std::string damage_reduction{"unavailable"};
    std::string omnivamp{"unavailable"};
    std::string role{"unavailable"};
    std::string ability{"unavailable"};
    std::string items{"unavailable"};
    std::string traits{"unavailable"};
};

struct CombatUnit
{
    // --------------------------------------------------------
    // Identity
    // --------------------------------------------------------

    int id = -1;

    std::string api_name;
    std::string name;

    int star = 1;

    UnitTeam team = UnitTeam::PLAYER_A;
    UnitRole role = UnitRole::FIGHTER;

    // --------------------------------------------------------
    // Position
    // --------------------------------------------------------

    CombatPosition position;

    // --------------------------------------------------------
    // Base combat state
    // --------------------------------------------------------

    float hp = 0.0f;
    float max_hp = 0.0f;

    float mana = 0.0f;
    float max_mana = 100.0f;

    // --------------------------------------------------------
    // Offensive stats
    // --------------------------------------------------------

    float attack_damage = 0.0f;
    float ability_power = 0.0f;

    float attack_speed = 1.0f;

    float attack_range = 1.0f;

    float critical_strike_chance = 0.0f;
    float critical_strike_damage = 1.0f;

    // --------------------------------------------------------
    // Defensive stats
    // --------------------------------------------------------

    float armor = 0.0f;
    float magic_resist = 0.0f;

    // --------------------------------------------------------
    // Combat modifiers
    // --------------------------------------------------------

    float damage_amplification = 0.0f;
    float damage_reduction = 0.0f;

    float omnivamp = 0.0f;

    // --------------------------------------------------------
    // Ability
    // --------------------------------------------------------

    CombatAbility ability;

    // --------------------------------------------------------
    // Equipment
    // --------------------------------------------------------

    std::vector<CombatItem> items;

    // --------------------------------------------------------
    // Traits
    // --------------------------------------------------------

    std::vector<CombatTrait> traits;

    // --------------------------------------------------------
    // State flags
    // --------------------------------------------------------

    bool alive = true;
    bool can_move = true;
    bool can_attack = true;
    bool can_cast = true;

    // --------------------------------------------------------
    // Metadata
    // --------------------------------------------------------

    int source_board_position = -1;
    std::string source_unit_uuid;
    CombatInputProvenance provenance;
};


// ============================================================
// Team
// ============================================================

struct CombatTeam
{
    UnitTeam team = UnitTeam::PLAYER_A;

    int player_id = -1;

    float player_hp = 100.0f;

    std::vector<CombatUnit> units;
};


// ============================================================
// Combat modifiers
// ============================================================

struct CombatModifier
{
    std::string id;
    std::string source;

    float attack_damage = 0.0f;
    float ability_power = 0.0f;
    float attack_speed = 0.0f;

    float health = 0.0f;
    float armor = 0.0f;
    float magic_resist = 0.0f;

    float damage_amplification = 0.0f;
    float damage_reduction = 0.0f;

    float duration = 0.0f;

    bool temporary = false;
};


// ============================================================
// Combat configuration
// ============================================================

struct CombatConfig
{
    // --------------------------------------------------------
    // Board
    // --------------------------------------------------------

    int board_rows = 4;
    int board_cols = 7;

    // --------------------------------------------------------
    // Simulation
    // --------------------------------------------------------

    float max_duration = 30.0f;

    // Segurança contra bugs no engine.
    std::uint64_t max_events = 100000;

    // --------------------------------------------------------
    // RNG
    // --------------------------------------------------------

    std::uint64_t seed = 0;

    bool deterministic = true;

    // --------------------------------------------------------
    // Debug
    // --------------------------------------------------------

    bool debug = false;

    bool record_events = false;

    bool record_damage = false;

    bool record_targets = false;

    bool record_positions = false;

    bool record_mana = false;

    bool record_abilities = false;

    // Test/profile-only counters for proving event-loop work is indexed.
    bool collect_effect_profile = false;
};


// ============================================================
// Complete combat input
// ============================================================

struct CombatInput
{
    // --------------------------------------------------------
    // Match
    // --------------------------------------------------------

    std::uint64_t seed = 0;

    CombatContext context =
        CombatContext::PVP;

    // --------------------------------------------------------
    // Global configuration
    // --------------------------------------------------------

    CombatConfig config;

    // --------------------------------------------------------
    // Teams
    // --------------------------------------------------------

    CombatTeam player_a;

    CombatTeam player_b;

    // --------------------------------------------------------
    // Global modifiers
    // --------------------------------------------------------

    std::vector<CombatModifier> global_modifiers;
};

} // namespace tft