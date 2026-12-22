#include "lobby/NativeWorkerPool.hpp"

#include <algorithm>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cstddef>
#include <thread>

int main() {
    tft::NativeWorkerPool pool(3);
    assert(pool.worker_count() == 3);

    std::atomic<int> active{0};
    std::atomic<int> maximum_active{0};
    std::atomic<int> visited{0};

    pool.parallel_for(7, [&](std::size_t) {
        const int current = active.fetch_add(1, std::memory_order_relaxed) + 1;
        int observed = maximum_active.load(std::memory_order_relaxed);
        while (current > observed &&
               !maximum_active.compare_exchange_weak(
                   observed, current, std::memory_order_relaxed)) {
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(8));
        visited.fetch_add(1, std::memory_order_relaxed);
        active.fetch_sub(1, std::memory_order_relaxed);
    });

    assert(visited.load(std::memory_order_relaxed) == 7);
    assert(maximum_active.load(std::memory_order_relaxed) > 1);

    tft::NativeWorkerPool serial_pool(1);
    assert(serial_pool.worker_count() == 1);
    int serial_visits = 0;
    serial_pool.parallel_for(4, [&](std::size_t) { ++serial_visits; });
    assert(serial_visits == 4);
    return 0;
}
