#include "counterfactual/RandomEngineState.hpp"

#include <cassert>
#include <cstdint>
#include <random>
#include <string>

int main() {
    std::mt19937_64 source{0xA11CEULL};
    for (int i = 0; i < 19; ++i) (void)source();

    const auto serialized =
        tft::counterfactual::capture_random_engine_state(source);

    std::mt19937_64 restored{7};
    assert(tft::counterfactual::restore_random_engine_state(restored, serialized));

    // The complete future stream, not just the next value, must match.
    for (int i = 0; i < 128; ++i) {
        assert(source() == restored());
    }

    std::mt19937_64 unchanged{99};
    const auto before = tft::counterfactual::capture_random_engine_state(unchanged);
    assert(!tft::counterfactual::restore_random_engine_state(
        unchanged, "not-a-valid-rng-state"));
    assert(tft::counterfactual::capture_random_engine_state(unchanged) == before);

    auto trailing_garbage = serialized + " trailing";
    assert(!tft::counterfactual::restore_random_engine_state(
        unchanged, trailing_garbage));
    assert(tft::counterfactual::capture_random_engine_state(unchanged) == before);
    return 0;
}
