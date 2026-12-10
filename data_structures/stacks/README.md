# Stacks in Python (`ArrayStack` & `LinkedStack`)

Two interchangeable **LIFO (Last-In, First-Out)** stack implementations built from scratch in Python: **`ArrayStack`** (backed by a dynamic Python `list`) and **`LinkedStack`** (backed by a singly linked `Node` chain). Both expose an identical public interface to highlight memory layout and worst-case vs. amortized time complexity trade-offs.

---

##  Architectural Comparison

| Feature | `ArrayStack` | `LinkedStack` |
|---|---|---|
| **Backing Structure** | Contiguous dynamic array (`list`) | Singly linked nodes (`Node`) |
| **`push(element)`** | `O(1)` amortized (occasional `O(n)` resize) | `O(1)` strict worst-case |
| **`pop()`** | `O(1)` | `O(1)` |
| **`peek()`** | `O(1)` | `O(1)` |
| **Memory Overhead** | Low (no per-element pointers) | Higher (`next` pointer per node) |
| **Cache Locality** | High (contiguous memory block) | Low (scattered heap allocations) |

---

##  Shared Interface & Methods

| Method | Description | Time Complexity |
|---|---|---|
| `__init__()` | Initializes an empty stack. | `O(1)` |
| `push(element)` | Pushes a new element onto the top of the stack. | `O(1)`* |
| `pop()` | Removes and returns the top element; raises `IndexError` if empty. | `O(1)` |
| `peek()` | Returns the top element without removing it; raises `IndexError` if empty. | `O(1)` |
| `is_empty()` | Returns `True` if the stack contains no elements, otherwise `False`. | `O(1)` |
| `__len__()` | Returns the current number of elements via `len()`. | `O(1)` |
| `__str__()` | Returns a top-down visual representation (e.g., `Top -> 30 -> 20 -> 10`). | `O(n)` |

*\*`O(1)` amortized for `ArrayStack`; `O(1)` strict worst-case for `LinkedStack`.*

---

##  Usage Example

```python
from data_structures.stacks.array_stack import ArrayStack
from data_structures.stacks.linked_stack import LinkedStack

# Both implementations share the exact same API
for StackImpl in (ArrayStack, LinkedStack):
    stack = StackImpl()
    stack.push(10)
    stack.push(20)
    stack.push(30)

    print(f"{StackImpl.__name__}: {stack}")  # Top -> 30 -> 20 -> 10
    print(f"Peek: {stack.peek()}")           # 30
    print(f"Popped: {stack.pop()}")          # 30
    print(f"Size: {len(stack)}")             # 2
```

