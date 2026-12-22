#pragma once

#include <atomic>
#include <condition_variable>
#include <cstddef>
#include <functional>
#include <mutex>
#include <thread>
#include <utility>
#include <vector>

namespace tft {

// Persistent, bounded worker set for independent native lobby tasks.
// The submitting thread owns task setup and waits for a full barrier before
// reading results. Tasks must not access Python objects or shared mutable state.
class NativeWorkerPool {
public:
    explicit NativeWorkerPool(std::size_t worker_count) {
        if (worker_count <= 1) return;
        workers_.reserve(worker_count);
        try {
            for (std::size_t i = 0; i < worker_count; ++i) {
                workers_.emplace_back([this] { worker_loop(); });
            }
        } catch (...) {
            shutdown();
            throw;
        }
    }

    NativeWorkerPool(const NativeWorkerPool&) = delete;
    NativeWorkerPool& operator=(const NativeWorkerPool&) = delete;

    ~NativeWorkerPool() { shutdown(); }

    std::size_t worker_count() const noexcept {
        return workers_.empty() ? 1 : workers_.size();
    }

    template <typename Function>
    void parallel_for(std::size_t count, Function&& function) {
        if (count == 0) return;
        if (workers_.empty()) {
            for (std::size_t index = 0; index < count; ++index) function(index);
            return;
        }

        {
            std::lock_guard<std::mutex> lock(mutex_);
            task_ = std::forward<Function>(function);
            task_count_ = count;
            next_index_.store(0, std::memory_order_relaxed);
            remaining_workers_ = workers_.size();
            ++generation_;
        }
        work_available_.notify_all();

        std::unique_lock<std::mutex> lock(mutex_);
        work_complete_.wait(lock, [this] { return remaining_workers_ == 0; });
        task_ = {};
        task_count_ = 0;
    }

    void shutdown() noexcept {
        {
            std::lock_guard<std::mutex> lock(mutex_);
            if (stopping_) return;
            stopping_ = true;
            ++generation_;
        }
        work_available_.notify_all();
        for (auto& worker : workers_) {
            if (worker.joinable()) worker.join();
        }
        workers_.clear();
    }

private:
    void worker_loop() {
        std::size_t observed_generation = 0;
        for (;;) {
            std::function<void(std::size_t)> task;
            std::size_t task_count = 0;
            {
                std::unique_lock<std::mutex> lock(mutex_);
                work_available_.wait(lock, [this, observed_generation] {
                    return stopping_ || generation_ != observed_generation;
                });
                if (stopping_) return;
                observed_generation = generation_;
                task = task_;
                task_count = task_count_;
            }

            for (;;) {
                const auto index = next_index_.fetch_add(1, std::memory_order_relaxed);
                if (index >= task_count) break;
                try {
                    task(index);
                } catch (...) {
                    // Batch call sites capture per-lobby exceptions in their
                    // indexed result slots; no exception may escape a worker.
                }
            }

            {
                std::lock_guard<std::mutex> lock(mutex_);
                if (--remaining_workers_ == 0) work_complete_.notify_one();
            }
        }
    }

    std::vector<std::thread> workers_;
    std::mutex mutex_;
    std::condition_variable work_available_;
    std::condition_variable work_complete_;
    std::function<void(std::size_t)> task_;
    std::atomic<std::size_t> next_index_{0};
    std::size_t task_count_{0};
    std::size_t remaining_workers_{0};
    std::size_t generation_{0};
    bool stopping_{false};
};

} // namespace tft
