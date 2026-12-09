
import sys
import os
import unittest

# Add the src folder to Python's search path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_PATH = os.path.join(PROJECT_ROOT, "src")
sys.path.insert(0, SRC_PATH)

from lru_cache import LRUCache


class TestLRUCache(unittest.TestCase):

    def setUp(self):
        self.cache = LRUCache(3)

    def test_put_and_get(self):
        self.cache.put("file1.txt", "Hello")
        self.assertEqual(self.cache.get("file1.txt"), "Hello")

    def test_cache_miss(self):
        self.assertIsNone(self.cache.get("missing.txt"))

    def test_lru_eviction(self):
        self.cache.put("file1.txt", "One")
        self.cache.put("file2.txt", "Two")
        self.cache.put("file3.txt", "Three")

        self.cache.get("file1.txt")
        self.cache.put("file4.txt", "Four")

        self.assertIsNone(self.cache.get("file2.txt"))
        self.assertEqual(self.cache.get("file4.txt"), "Four")

    def test_remove(self):
        self.cache.put("file1.txt", "Hello")

        self.assertTrue(self.cache.remove("file1.txt"))
        self.assertIsNone(self.cache.get("file1.txt"))

    def test_statistics(self):
        self.cache.put("file1.txt", "Hello")

        self.cache.get("file1.txt")
        self.cache.get("missing.txt")

        stats = self.cache.get_stats()

        self.assertEqual(stats["hits"], 1)
        self.assertEqual(stats["misses"], 1)
        self.assertEqual(stats["total_requests"], 2)


if __name__ == "__main__":
    unittest.main()
