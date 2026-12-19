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