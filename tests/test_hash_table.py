import unittest
from data_structures.hash_tables.hash_table import HashTable


class TestHashTable(unittest.TestCase):

    def setUp(self):
        self.ht = HashTable()

    def test_initialization(self):
        self.assertTrue(self.ht.is_empty())
        self.assertEqual(len(self.ht), 0)
        self.assertEqual(str(self.ht), "Empty hash table")

        with self.assertRaises(ValueError):
            HashTable(0)
        with self.assertRaises(ValueError):
            HashTable(-4)

    def test_put_get_and_update(self):
        self.ht.put("apple", 10)
        self.ht.put("banana", 20)

        self.assertFalse(self.ht.is_empty())
        self.assertEqual(len(self.ht), 2)
        self.assertEqual(self.ht.get("apple"), 10)
        self.assertEqual(self.ht.get("banana"), 20)
        self.assertTrue(self.ht.contains("apple"))
        self.assertFalse(self.ht.contains("cherry"))

        # Updating an existing key should overwrite its value without changing size
        self.ht.put("apple", 99)
        self.assertEqual(self.ht.get("apple"), 99)
        self.assertEqual(len(self.ht), 2)

    def test_remove(self):
        self.ht.put("alpha", 1)
        self.ht.put("beta", 2)

        self.assertEqual(self.ht.remove("alpha"), 1)
        self.assertFalse(self.ht.contains("alpha"))
        self.assertEqual(len(self.ht), 1)
        self.assertEqual(self.ht.get("beta"), 2)

        self.assertEqual(self.ht.remove("beta"), 2)
        self.assertTrue(self.ht.is_empty())
        self.assertEqual(len(self.ht), 0)
        self.assertEqual(str(self.ht), "Empty hash table")

    def test_missing_key_exceptions(self):
        with self.assertRaises(KeyError):
            self.ht.get("missing")

        with self.assertRaises(KeyError):
            self.ht.remove("missing")

        self.ht.put("temp", 100)
        self.ht.remove("temp")

        with self.assertRaises(KeyError):
            self.ht.remove("temp")

    def test_hash_collisions_and_pointer_cleanup(self):
        class _CollidingKey:
            def __init__(self, name: str):
                self.name = name

            def __hash__(self) -> int:
                return 42

            def __eq__(self, other) -> bool:
                return isinstance(other, _CollidingKey) and self.name == other.name

            def __str__(self) -> str:
                return self.name

        ht = HashTable(capacity=8)
        k1, k2, k3 = _CollidingKey("a"), _CollidingKey("b"), _CollidingKey("c")

        # 42 % 8 == 2: all three keys collide into Bucket 2
        ht.put(k1, 1)
        ht.put(k2, 2)
        ht.put(k3, 3)

        self.assertEqual(len(ht), 3)
        self.assertEqual(str(ht), "Bucket 2: (c: 3) -> (b: 2) -> (a: 1)")

        # Update middle node in the collision chain
        ht.put(k2, 22)
        self.assertEqual(ht.get(k2), 22)
        self.assertEqual(len(ht), 3)

        # Remove middle node (k2); head (k3) and tail (k1) must stay intact
        self.assertEqual(ht.remove(k2), 22)
        self.assertFalse(ht.contains(k2))
        self.assertEqual(ht.get(k3), 3)
        self.assertEqual(ht.get(k1), 1)

        # Remove head node (k3) and confirm its .next pointer is severed
        head_node = ht._buckets[2]
        self.assertEqual(ht.remove(k3), 3)
        self.assertIsNone(head_node.next)
        self.assertEqual(ht.get(k1), 1)

        # Remove last remaining node (k1); bucket should reset to None
        self.assertEqual(ht.remove(k1), 1)
        self.assertIsNone(ht._buckets[2])
        self.assertTrue(ht.is_empty())

    def test_resize_and_rehash(self):
        # 6 / 8 == 0.75 (equal to threshold, must NOT resize yet)
        for i in range(6):
            self.ht.put(i, i * 10)
        self.assertEqual(len(self.ht._buckets), HashTable.DEFAULT_CAPACITY)

        # 7th key (9) pushes load factor to 7 / 8 == 0.875 > 0.75 -> resizes to 16
        self.ht.put(9, 90)
        self.assertEqual(len(self.ht._buckets), 16)
        self.assertEqual(len(self.ht), 7)

        # Key 9 hashed to bucket 1 at capacity 8 (9 % 8); must rehash to bucket 9 (9 % 16)
        self.assertEqual(self.ht._hash(9), 9)
        self.assertEqual(self.ht._buckets[9].key, 9)
        self.assertEqual(self.ht._buckets[9].value, 90)

        for i in range(6):
            self.assertEqual(self.ht.get(i), i * 10)


if __name__ == "__main__":
    unittest.main()