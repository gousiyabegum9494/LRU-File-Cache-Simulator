from cache_node import CacheNode


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}

        self.hits = 0
        self.misses = 0
        self.evictions = 0

        self.head = CacheNode(None, None)
        self.tail = CacheNode(None, None)

        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        previous = node.prev
        next_node = node.next

        previous.next = next_node
        next_node.prev = previous

    def _add_to_front(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.cache:
            self.misses += 1
            return None

        node = self.cache[key]

        self._remove(node)
        self._add_to_front(node)

        self.hits += 1

        return node.value

    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            self._remove(node)
            self._add_to_front(node)

            return

        node = CacheNode(key, value)

        self.cache[key] = node
        self._add_to_front(node)

        if len(self.cache) > self.capacity:
            lru_node = self.tail.prev

            self._remove(lru_node)
            del self.cache[lru_node.key]

            self.evictions += 1

    def remove(self, key):
        if key not in self.cache:
            return False

        node = self.cache[key]

        self._remove(node)
        del self.cache[key]

        return True

    def display(self):
        current = self.head.next

        print("MRU → LRU")

        while current != self.tail:
            print(current.key, end="")

            if current.next != self.tail:
                print(" → ", end="")

            current = current.next

        print()

    def get_stats(self):
        total_requests = self.hits + self.misses

        if total_requests > 0:
            hit_rate = (self.hits / total_requests) * 100
            miss_rate = (self.misses / total_requests) * 100
        else:
            hit_rate = 0
            miss_rate = 0

        return {
            "total_requests": total_requests,
            "hits": self.hits,
            "misses": self.misses,
            "evictions": self.evictions,
            "hit_rate": round(hit_rate, 2),
            "miss_rate": round(miss_rate, 2)
        }