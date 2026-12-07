
#pragma once

#include "lobby/ChampionCatalog.hpp"

#include <array>
#include <cstdint>
#include <optional>
#include <utility>
#include <random>
#include <string>
#include <unordered_map>
#include <vector>

namespace tft {

class UnitPool {
public:
    struct Snapshot {
        static constexpr std::uint32_t kVersion = 1;
        std::uint32_t version{kVersion};
        std::vector<std::pair<std::int32_t, std::int32_t>> available_by_champion;
    };

    [[nodiscard]] Snapshot capture_snapshot() const;
    [[nodiscard]] bool validate_snapshot(const Snapshot& snapshot) const noexcept;
    [[nodiscard]] bool restore_snapshot(const Snapshot& snapshot) noexcept;
    explicit UnitPool(const ChampionCatalog& catalog);

    // Quantas cópias deste campeão ainda estão disponíveis?
    std::int32_t available(std::int32_t champion_internal_id) const;

    // Quantas cópias existem no estoque inicial?
    std::int32_t initial_count(std::int32_t champion_internal_id) const;

    // Tenta retirar uma cópia do estoque.
    // Retorna false se o campeão não existir ou estiver esgotado.
    bool take(std::int32_t champion_internal_id);

    // Sorteia e retira uma cópia disponível de determinado custo.
    std::optional<std::int32_t> draw_by_cost(std::int32_t cost, std::mt19937_64& rng);

    // Devolve uma cópia ao estoque.
    // Retorna false se o ID for inválido ou o estoque já estiver cheio.
    bool give_back(std::int32_t champion_internal_id);

    // Restaura todos os estoques às quantidades iniciais.
    void reset();

    // Verifica se ainda existe pelo menos uma cópia disponível.
    bool has_available(std::int32_t champion_internal_id) const;

    // Soma todas as cópias atualmente disponíveis.
    std::int64_t total_available() const;

    // Verifica se todas as quantidades estão dentro dos limites.
    bool validate() const;

private:
    const ChampionCatalog& catalog_;

    // IDs agrupados por custo, na mesma ordem do catálogo. O estoque muda
    // durante a partida, mas a lista de candidatos possíveis por custo não.
    std::array<std::vector<std::int32_t>, 5> ids_by_cost_;

    // Estoque atual por ID interno do campeão.
    std::unordered_map<std::int32_t, std::int32_t> available_;

    // Quantidade original de cada campeão.
    std::unordered_map<std::int32_t, std::int32_t> initial_counts_;

    static std::int32_t copies_for_cost(std::int32_t cost);
};

} // namespace tft
