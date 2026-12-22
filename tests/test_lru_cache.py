import pytest

from backend.cache.lru_cache import LRUCache


def test_cache_miss():
    cache = LRUCache(2)

    assert cache.get("A") is None


def test_lru_eviction():
    cache = LRUCache(2)

    cache.put("A", 1)
    cache.put("B", 2)
    cache.put("C", 3)

    assert cache.get("A") is None
    assert cache.get("B") == 2
    assert cache.get("C") == 3


def test_get_updates_recency():
    cache = LRUCache(2)

    cache.put("A", 1)
    cache.put("B", 2)

    cache.get("A")

    cache.put("C", 3)

    assert cache.get("B") is None
    assert cache.get("A") == 1


def test_update_existing_key():
    cache = LRUCache(2)

    cache.put("A", 1)
    cache.put("B", 2)

    cache.put("A", 100)

    cache.put("C", 3)

    assert cache.get("A") == 100
    assert cache.get("B") is None


def test_ttl_expiration(monkeypatch):
    current_time = [100.0]

    monkeypatch.setattr(
        "backend.cache.lru_cache.time.monotonic", lambda: current_time[0]
    )

    cache = LRUCache(2, ttl=10)

    cache.put("A", 1)

    current_time[0] = 111.0

    assert cache.get("A") is None
    assert "A" not in cache.cache


def test_capacity_one():
    cache = LRUCache(1)

    cache.put("A", 1)
    cache.put("B", 2)

    assert cache.get("A") is None
    assert cache.get("B") == 2


def test_invalid_configuration():
    with pytest.raises(ValueError):
        LRUCache(0)

    with pytest.raises(ValueError):
        LRUCache(2, ttl=0)

    with pytest.raises(TypeError):
        LRUCache(1.5)


def test_cache_statistics():
    cache = LRUCache(2)

    cache.put("A", 1)

    cache.get("A")  # Hit
    cache.get("B")  # Miss

    cache.put("B", 2)
    cache.put("C", 3)  # Eviction

    stats = cache.get_stats()

    assert stats["hits"] == 1
    assert stats["misses"] == 1
    assert stats["evictions"] == 1
    assert stats["hit_rate"] == 50.0
