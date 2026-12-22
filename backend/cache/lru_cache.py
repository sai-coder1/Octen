import time
import logging
import threading

logger = logging.getLogger(__name__)


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None
        self.expires_at = None


class LRUCache:

    def __init__(self, capacity, ttl=600):

        if not isinstance(capacity, int) or isinstance(capacity, bool):
            raise TypeError("Capacity must be an integer.")

        if capacity <= 0:
            raise ValueError("Capacity must be greater than zero.")

        if isinstance(ttl, bool) or not isinstance(ttl, (int, float)):
            raise TypeError("TTL must be a number.")

        if ttl <= 0:
            raise ValueError("TTL must be greater than zero.")

        self.capacity = capacity
        self.ttl = ttl

        self.cache = {}

        self.head = Node(None, None)
        self.tail = Node(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head

        self.hits = 0
        self.misses = 0
        self.evictions = 0

        self.lock = threading.Lock()

    def add_to_mru(self, node):

        node.prev = self.tail.prev
        node.next = self.tail

        self.tail.prev.next = node
        self.tail.prev = node

    def remove_node(self, node):

        node.prev.next = node.next
        node.next.prev = node.prev

    def get(self, key):

        with self.lock:

            if key not in self.cache:
                self.misses += 1
                return None

            node = self.cache[key]

            if time.monotonic() >= node.expires_at:

                logger.info("Cache entry expired")

                self.remove_node(node)
                del self.cache[key]

                self.misses += 1

                return None

            self.remove_node(node)
            self.add_to_mru(node)

            self.hits += 1

            return node.value

    def put(self, key, value):

        with self.lock:

            if key in self.cache:

                node = self.cache[key]

                node.value = value
                node.expires_at = time.monotonic() + self.ttl

                self.remove_node(node)
                self.add_to_mru(node)

            else:

                node = Node(key, value)

                node.expires_at = time.monotonic() + self.ttl

                self.cache[key] = node
                self.add_to_mru(node)

            if len(self.cache) > self.capacity:

                lru_node = self.head.next

                self.remove_node(lru_node)
                del self.cache[lru_node.key]

                self.evictions += 1

                logger.info("Evicted least recently used entry")

    def get_stats(self):

        with self.lock:

            total_requests = self.hits + self.misses

            hit_rate = (self.hits / total_requests) * 100 if total_requests > 0 else 0

            return {
                "hits": self.hits,
                "misses": self.misses,
                "evictions": self.evictions,
                "hit_rate": round(hit_rate, 2),
            }
