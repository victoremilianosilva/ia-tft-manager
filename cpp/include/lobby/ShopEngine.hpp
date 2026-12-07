#pragma once
#include "counterfactual/RandomEngineState.hpp"
#include "lobby/TftEngine.hpp"
#include "lobby/UnitInstanceFactory.hpp"
#include "lobby/UnitPool.hpp"
#include <array>
#include <cstdint>
#include <optional>
#include <random>
#include <string>
namespace tft {
class ShopEngine {
public:
    struct Snapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::string rng_state;
        std::array<std::optional<UnitInstance>, kShopSlots> offers{};
        std::array<std::uint64_t, kShopSlots> offer_revisions{};
        bool locked{false};
        std::optional<std::vector<std::int32_t>> next_roll_for_testing;
    };

    [[nodiscard]] Snapshot capture_snapshot() const;
    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const;
    [[nodiscard]] bool restore_snapshot(const Snapshot& snapshot);
    explicit ShopEngine(UnitPool& pool, UnitInstanceFactory& factory, std::uint64_t seed = 0);
    void roll(std::int32_t level, bool force = false);
    void reroll(std::int32_t level);
    bool set_locked(bool locked) noexcept;
    bool toggle_lock() noexcept;
    bool is_locked() const noexcept;
    const std::array<std::optional<UnitInstance>, kShopSlots>& offers() const noexcept;
    const std::array<std::uint64_t, kShopSlots>& offer_revisions() const noexcept;
    const UnitInstance* get_unit(std::int32_t slot) const noexcept;
    std::optional<UnitInstance> take_unit(std::int32_t slot);
    void return_current_shop();
    void reset();
    bool set_offer_for_testing(std::int32_t slot, UnitInstance unit);
    bool set_next_roll_for_testing(const std::vector<std::int32_t>& champion_internal_ids);

    // Fonte única das probabilidades por nível, compartilhada pelo shop e
    // pelo CompositionPlanner. Inline para também ser utilizável por testes
    // unitários que não linkam a implementação completa da loja.
    [[nodiscard]] static const std::array<std::array<double, 5>, 10>& odds_by_level() {
        static const std::array<std::array<double, 5>, 10> odds{{
            {{1.00,0.00,0.00,0.00,0.00}}, {{1.00,0.00,0.00,0.00,0.00}},
            {{0.75,0.25,0.00,0.00,0.00}}, {{0.55,0.30,0.15,0.00,0.00}},
            {{0.45,0.33,0.20,0.02,0.00}}, {{0.30,0.40,0.25,0.05,0.00}},
            {{0.19,0.30,0.40,0.10,0.01}}, {{0.15,0.20,0.32,0.30,0.03}},
            {{0.10,0.17,0.25,0.33,0.15}}, {{0.05,0.10,0.20,0.40,0.25}}
        }};
        return odds;
    }

private:
    UnitPool& pool_;
    UnitInstanceFactory& factory_;
    std::mt19937_64 rng_;
    std::array<std::optional<UnitInstance>, kShopSlots> offers_{};
    std::array<std::uint64_t, kShopSlots> offer_revisions_{};
    void advance_offer_revision(std::size_t slot);
    bool locked_{false};
    std::optional<std::vector<std::int32_t>> next_roll_for_testing_;
    std::int32_t roll_cost(std::int32_t level);
    std::optional<UnitInstance> draw(std::int32_t cost);
};
} // namespace tft
