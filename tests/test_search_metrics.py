from types import SimpleNamespace

from backend.services import search_service


def reset_metrics():
    search_service.search_cache = search_service.LRUCache(100)

    with search_service.metrics_lock:
        search_service.search_metrics.update(
            {
                "total_search_requests": 0,
                "cached_requests": 0,
                "uncached_requests": 0,
                "cached_response_time_total": 0.0,
                "uncached_response_time_total": 0.0,
                "api_attempts": 0,
            }
        )


class FakeOcten:
    def __init__(self, **kwargs):
        self.search = SimpleNamespace(search=self.fake_search)

    def fake_search(self, **kwargs):
        return SimpleNamespace(results=[])

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


def test_search_metrics_cache_hit(monkeypatch):
    reset_metrics()
    monkeypatch.setattr(search_service, "Octen", FakeOcten)

    search_service.search_web("Python", 3)
    search_service.search_web("Python", 3)

    stats = search_service.get_search_stats()

    assert stats["total_search_requests"] == 2
    assert stats["cached_requests"] == 1
    assert stats["uncached_requests"] == 1
    assert stats["cache"]["hits"] == 1
    assert stats["cache"]["misses"] == 1
    assert stats["api_attempts"] == 1


def test_different_queries_cause_cache_misses(monkeypatch):
    reset_metrics()
    monkeypatch.setattr(search_service, "Octen", FakeOcten)

    search_service.search_web("Python", 3)
    search_service.search_web("Machine Learning", 3)

    stats = search_service.get_search_stats()

    assert stats["total_search_requests"] == 2
    assert stats["cached_requests"] == 0
    assert stats["uncached_requests"] == 2
    assert stats["api_attempts"] == 2


def test_response_times_are_non_negative(monkeypatch):
    reset_metrics()
    monkeypatch.setattr(search_service, "Octen", FakeOcten)

    search_service.search_web("Python", 3)
    search_service.search_web("Python", 3)

    stats = search_service.get_search_stats()

    assert stats["avg_cached_response_time_ms"] >= 0
    assert stats["avg_uncached_response_time_ms"] >= 0
