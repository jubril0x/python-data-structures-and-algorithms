# Queues in Python (`ArrayQueue` & `LinkedQueue`)

Two interchangeable **FIFO (First-In, First-Out)** queue implementations in Python: **`ArrayQueue`** (backed by a circular dynamic array / ring buffer) and **`LinkedQueue`** (backed by a singly linked `Node` chain with `front` and `rear` pointers). Both expose an identical public interface to highlight circular indexing, memory layout, and worst-case vs. amortized time complexity trade-offs.

---

## Architectural Comparison

| Feature | `ArrayQueue` | `LinkedQueue` |
|---|---|---|
| **Backing Structure** | Circular dynamic array (`list` ring buffer) | Singly linked nodes (`Node`) with `front` & `rear` |
| **`enqueue(element)`** | `O(1)` amortized (occasional `O(n)` unwrap/resize) | `O(1)` strict worst-case |
| **`dequeue()`** | `O(1)` | `O(1)` |
| **`peek()`** | `O(1)` | `O(1)` |
| **Memory Overhead** | Low (pre-allocated slots, no pointers) | Higher (`next` pointer per node) |
| **Cache Locality** | High (contiguous memory block) | Low (scattered heap allocations) |

---

## Shared Interface & Methods

| Method | Description | Time Complexity |
|---|---|---|
| `__init__()` | Initializes an empty queue. | `O(1)` |
| `enqueue(element)` | Appends a new element to the rear of the queue. | `O(1)`* |
| `dequeue()` | Removes and returns the front element; raises `IndexError` if empty. | `O(1)` |
| `peek()` | Returns the front element without removing it; raises `IndexError` if empty. | `O(1)` |
| `is_empty()` | Returns `True` if the queue contains no elements, otherwise `False`. | `O(1)` |
| `__len__()` | Returns the current number of elements via `len()`. | `O(1)` |
| `__str__()` | Returns a front-to-rear visual representation (e.g., `Front -> 10 -> 20 -> 30`). | `O(n)` |

*\*`O(1)` amortized for `ArrayQueue`; `O(1)` strict worst-case for `LinkedQueue`.*

---

## Usage Example

```python
from data_structures.queues.array_queue import ArrayQueue
from data_structures.queues.linked_queue import LinkedQueue

# Both implementations share the exact same API
for QueueImpl in (ArrayQueue, LinkedQueue):
    queue = QueueImpl()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    print(f"{QueueImpl.__name__}: {queue}")  # Front -> 10 -> 20 -> 30
    print(f"Peek: {queue.peek()}")           # 10
    print(f"Dequeued: {queue.dequeue()}")    # 10
    print(f"Size: {len(queue)}")             # 2
```
