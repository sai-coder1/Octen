import time
from statistics import mean

from backend.cache.lru_cache import LRUCache

API_SIMULATED_DELAY = 0.1
ITERATIONS = 20


def simulated_api_call(query):
    """Simulate an external API response taking 100 ms."""
    time.sleep(API_SIMULATED_DELAY)
    return f"Results for {query}"


def benchmark_without_cache():
    times = []

    for i in range(ITERATIONS):
        start = time.perf_counter()

        simulated_api_call("Python")

        times.append((time.perf_counter() - start) * 1000)

    return times


def benchmark_with_cache():
    cache = LRUCache(capacity=10)
    times = []

    for i in range(ITERATIONS):
        start = time.perf_counter()

        result = cache.get("Python")

        if result is None:
            result = simulated_api_call("Python")
            cache.put("Python", result)

        times.append((time.perf_counter() - start) * 1000)

    return times


def main():
    uncached_times = benchmark_without_cache()
    cached_times = benchmark_with_cache()

    uncached_avg = mean(uncached_times)
    cached_avg = mean(cached_times)

    improvement = ((uncached_avg - cached_avg) / uncached_avg) * 100

    print("\n========== CACHE BENCHMARK ==========")
    print(f"Iterations: {ITERATIONS}")
    print(f"Simulated API delay: {API_SIMULATED_DELAY * 1000:.0f} ms")

    print(f"\nWithout cache: {uncached_avg:.2f} ms")
    print(f"With cache:    {cached_avg:.2f} ms")

    print(f"\nAverage latency reduction: {improvement:.2f}%")
    print("=====================================")


if __name__ == "__main__":
    main()
