
#include "lobby/UnitPool.hpp"

#include <algorithm>
#include <random>
#include <stdexcept>

namespace tft {

UnitPool::UnitPool(const ChampionCatalog& catalog)
    : catalog_(catalog) {

    // Inicializa o estoque de cada campeão do catálogo.
    for (const auto& champion : catalog_.all()) {
        const auto id = champion.internal_id;
        const auto count = copies_for_cost(champion.cost);
        ids_by_cost_[static_cast<std::size_t>(champion.cost - 1)].push_back(id);

        // IDs duplicados indicam um problema no catálogo.
        if (!initial_counts_.emplace(id, count).second) {
            throw std::runtime_error(
                "ID interno duplicado ao inicializar UnitPool."
            );
        }

        available_.emplace(id, count);
    }

    if (!validate()) {
        throw std::runtime_error(
            "UnitPool foi inicializado com estoque inválido."
        );
    }
}

std::int32_t UnitPool::copies_for_cost(std::int32_t cost) {
    // Mantém as quantidades usadas pela implementação Python.
    switch (cost) {
        case 1: return 30;
        case 2: return 25;
        case 3: return 18;
        case 4: return 10;
        case 5: return 9;
        default:
            throw std::invalid_argument(
                "Custo inválido ao inicializar UnitPool."
            );
    }
}

std::int32_t UnitPool::available(
    std::int32_t champion_internal_id
) const {
    const auto it = available_.find(champion_internal_id);

    if (it == available_.end()) {
        return 0;
    }

    return it->second;
}

std::int32_t UnitPool::initial_count(
    std::int32_t champion_internal_id
) const {
    const auto it = initial_counts_.find(champion_internal_id);

    if (it == initial_counts_.end()) {
        return 0;
    }

    return it->second;
}

bool UnitPool::take(std::int32_t champion_internal_id) {
    auto it = available_.find(champion_internal_id);

    // Campeão inexistente ou estoque esgotado.
    if (it == available_.end() || it->second <= 0) {
        return false;
    }

    --it->second;
    return true;
}

std::optional<std::int32_t> UnitPool::draw_by_cost(
    std::int32_t cost, std::mt19937_64& rng
) {
    if (cost < 1 || cost > static_cast<std::int32_t>(ids_by_cost_.size()))
        return std::nullopt;

    // TFT first chooses a cost, then chooses a champion proportionally
    // to the number of copies of that champion still in the shared bag.
    // A champion with one remaining copy must therefore be less likely than
    // one with thirty copies; choosing uniformly among non-empty IDs is wrong.
    const auto& cost_ids = ids_by_cost_[static_cast<std::size_t>(cost - 1)];
    std::int64_t remaining_copies = 0;
    for (const auto id : cost_ids) {
        remaining_copies += available(id);
    }
    if (remaining_copies <= 0) return std::nullopt;

    std::uniform_int_distribution<std::int64_t> choose(1, remaining_copies);
    auto selected_copy = choose(rng);
    for (const auto id : cost_ids) {
        const auto count = available(id);
        if (count <= 0) continue;
        if (selected_copy <= count) {
            if (!take(id)) return std::nullopt;
            return id;
        }
        selected_copy -= count;
    }
    return std::nullopt;
}

bool UnitPool::give_back(std::int32_t champion_internal_id) {
    auto it = available_.find(champion_internal_id);
    const auto initial_it = initial_counts_.find(champion_internal_id);

    // O ID precisa existir nos dois mapas.
    if (it == available_.end() ||
        initial_it == initial_counts_.end()) {
        return false;
    }

    // Evita devolver mais cópias do que o estoque original.
    if (it->second >= initial_it->second) {
        return false;
    }

    ++it->second;
    return true;
}

void UnitPool::reset() {
    // Reconstrói o estoque atual usando as quantidades originais.
    available_ = initial_counts_;
}

bool UnitPool::has_available(
    std::int32_t champion_internal_id
) const {
    return available(champion_internal_id) > 0;
}

std::int64_t UnitPool::total_available() const {
    std::int64_t total = 0;

    for (const auto& [id, count] : available_) {
        (void)id;
        total += count;
    }

    return total;
}

UnitPool::Snapshot UnitPool::capture_snapshot() const {
    Snapshot snapshot;
    snapshot.available_by_champion.reserve(available_.size());
    for (const auto& [champion_id, count] : available_) {
        snapshot.available_by_champion.emplace_back(champion_id, count);
    }
    std::sort(snapshot.available_by_champion.begin(),
              snapshot.available_by_champion.end());
    return snapshot;
}

bool UnitPool::validate_snapshot(const Snapshot& snapshot) const noexcept {
    if (snapshot.version != Snapshot::kVersion ||
        snapshot.available_by_champion.size() != initial_counts_.size()) {
        return false;
    }
    for (std::size_t i = 0; i < snapshot.available_by_champion.size(); ++i) {
        const auto [champion_id, count] = snapshot.available_by_champion[i];
        const auto initial = initial_counts_.find(champion_id);
        if (initial == initial_counts_.end() || count < 0 || count > initial->second) {
            return false;
        }
        if (i > 0 && snapshot.available_by_champion[i - 1].first == champion_id) {
            return false;
        }
    }
    return true;
}

bool UnitPool::restore_snapshot(const Snapshot& snapshot) {
    if (!validate_snapshot(snapshot)) return false;
    std::unordered_map<std::int32_t, std::int32_t> candidate;
    candidate.reserve(snapshot.available_by_champion.size());
    for (const auto& [champion_id, count] : snapshot.available_by_champion) {
        candidate.emplace(champion_id, count);
    }
    available_.swap(candidate);
    return validate();
}

bool UnitPool::validate() const {
    // Os mapas devem representar exatamente os mesmos campeões.
    if (available_.size() != initial_counts_.size()) {
        return false;
    }

    for (const auto& [id, initial] : initial_counts_) {
        const auto current_it = available_.find(id);

        if (current_it == available_.end()) {
            return false;
        }

        const auto current = current_it->second;

        // O estoque nunca pode ser negativo nem superar o inicial.
        if (initial < 0 || current < 0 || current > initial) {
            return false;
        }
    }

    return true;
}

} // namespace tft
