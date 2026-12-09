# Doubly Linked List in Python
Each node maintains references to both its preceding (`prev`) and succeeding (`next`) neighbors alongside **`head`** and **`tail`** pointers, achieving **`O(1)` constant-time insertions and deletions** at both ends of the list.

---

##  Features & Implemented Methods

| Method | Description | Time Complexity |
|---|---|---|
| `__init__()` | Initializes an empty list with `head = None`, `tail = None`, and `size = 0`. | `O(1)` |
| `__len__()` | Returns the total number of nodes using Python's built-in `len()`. | `O(1)` |
| `__str__()` | Returns a bidirectional string representation (e.g., `10<->20<->30`). | `O(n)` |
| `addFirst(element)` | Inserts a new node at the head of the list. | `O(1)` |
| `addLast(element)` | Appends a new node to the tail of the list. | `O(1)` |
| `addAtPosition(position, element)` | Inserts a new node at a specific 1-indexed position (`O(1)` at boundaries). | `O(n)` |
| `removeFirst()` | Removes and returns the element at the head of the list. | `O(1)` |
| `removeLast()` | Removes and returns the element at the tail using `tail.prev`. | `O(1)` |
| `removeAtPosition(position)` | Removes and returns the element at a specific 1-indexed position. | `O(n)` |

---

##  Architectural Highlights

* **$O(1)$ Tail Removal (`removeLast`):** Unlike a singly linked list—where removing the tail requires an $O(n)$ traversal from `head` to locate the second-to-last node—maintaining a `prev` pointer allows instant `O(1)` reassignment via `self.tail = self.tail.prev`.
* **In-Place Neighbor Bridging:** Middle insertions and deletions (`addAtPosition`, `removeAtPosition`) stitch surrounding nodes directly via `current.prev` and `current.next` without tracking an extra trailing pointer during traversal.
* **Space-Time Trade-off:** Achieving $O(1)$ bidirectional operations requires storing an extra pointer reference (`prev`) per node, increasing per-node memory overhead compared to a singly linked list.

---

##  Usage Example

```python
from data_structures.linked_lists.doubly_linked_list.doubly_linked_list import DoublyLinkedList

# Initialize the list
dll = DoublyLinkedList()

# Insert elements
dll.addFirst(10)          # List: 10
dll.addLast(30)           # List: 10<->30
dll.addAtPosition(2, 20)  # List: 10<->20<->30

print(dll)                # Output: 10<->20<->30
print(len(dll))           # Output: 3

# Remove elements
val1 = dll.removeFirst()       # Returns 10, List: 20<->30
val2 = dll.removeLast()        # Returns 30, List: 20
val3 = dll.removeAtPosition(1) # Returns 20, List: Empty list

print(dll)                # Output: Empty list
print(len(dll))           # Output: 0
```

---
