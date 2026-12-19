# Hash Table

This **Hash Table** uses a dynamic array of buckets for $O(1)$ average-case index access paired with **Separate Chaining** (singly linked `HashNode` chains) to resolve collisions. It includes automatic **load-factor resizing and rehashing** to prevent chain lengths from degrading performance toward $O(n)$.

---

##  Architecture & Trade-offs

| Feature | Design Choice |
|---|---|
| **Backing Structure** | Contiguous Python `list` of bucket heads (`HashNode` chains) |
| **Hash Compression** | `hash(key) % len(self._buckets)` |
| **Collision Resolution** | Separate chaining with $O(1)$ head prepending |
| **Default Capacity** | `8` buckets (configurable; must be `> 0`) |
| **Load Factor Threshold** | `0.75` — doubles bucket capacity and rehashes when exceeded |
| **Memory Overhead** | Higher than open addressing (`next` pointer per `HashNode` + empty bucket slots) |
| **Worst-Case Degeneration** | $O(n)$ lookup/insert/delete if many keys collide into the same bucket |

---

##  Public Interface & Methods

| Method | Description | Time Complexity (Avg / Worst) |
|---|---|---|
| `__init__(capacity=8)` | Initializes an empty hash table; raises `ValueError` if `capacity <= 0`. | $O(c)$ / $O(c)$ |
| `put(key, value)` | Inserts a new key-value pair or updates an existing key; triggers resize/rehash if load factor exceeds `0.75`. | $O(1)$\* / $O(n)$ |
| `get(key)` | Returns the value associated with `key`; raises `KeyError` if absent. | $O(1)$ / $O(n)$ |
| `remove(key)` | Removes and returns the value for `key`, detaching the node; raises `KeyError` if absent. | $O(1)$ / $O(n)$ |
| `contains(key)` | Returns `True` if `key` exists in the table, otherwise `False`. | $O(1)$ / $O(n)$ |
| `is_empty()` | Returns `True` if the table contains no entries, otherwise `False`. | $O(1)$ / $O(1)$ |
| `__len__()` | Returns the total number of stored key-value pairs via `len()`. | $O(1)$ / $O(1)$ |
| `__str__()` | Returns a bucket-by-bucket view (e.g., `Bucket 2: (c: 3) -> (b: 2)`) or `"Empty hash table"`. | $O(n + c)$ / $O(n + c)$ |

*\*Amortized over insertions due to occasional $O(n)$ rehashing when the bucket array doubles. $c$ denotes current bucket capacity.*

---

##  Usage Example

```python
from data_structures.hash_tables.hash_table import HashTable

ht = HashTable()
ht.put("apple", 10)
ht.put("banana", 20)
ht.put("apple", 99)  # Updates existing key in place

print(ht.get("apple"))        # 99
print(ht.contains("cherry"))  # False
print(ht.remove("banana"))    # 20
print(len(ht))                # 1
print(ht)                     # Bucket k: (apple: 99)
```
