#pragma once

#include <sstream>
#include <stdexcept>
#include <utility>
#include <string>
#include <type_traits>

namespace tft::counterfactual {

// Portable within the same standard-library/runtime build. Cross-toolchain
// persistence is intentionally not promised: the experiment manifest must
// also pin the compiler/runtime fingerprint before serialized RNG state is
// accepted by a replay runner.
template <class RandomEngine>
[[nodiscard]] std::string capture_random_engine_state(const RandomEngine& engine) {
    static_assert(std::is_default_constructible_v<RandomEngine>);
    std::ostringstream output;
    output << engine;
    if (!output) {
        throw std::runtime_error("failed to serialize random engine state");
    }
    return output.str();
}

template <class RandomEngine>
[[nodiscard]] bool restore_random_engine_state(
    RandomEngine& destination,
    const std::string& serialized
) {
    // Parse into a temporary first. A malformed state must never partially
    // mutate the live random stream.
    RandomEngine candidate{};
    std::istringstream input(serialized);
    input >> candidate;
    if (!input) return false;
    input >> std::ws;
    if (!input.eof()) return false;
    destination = std::move(candidate);
    return true;
}

} // namespace tft::counterfactual
