class HashNode:
    """
    Represents a key-value pair node in a separate chaining bucket.
    """
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    """
    A hash table resolving collisions via Separate Chaining and maintaining
    O(1) average lookup/insertion through dynamic load-factor resizing.
    """
    DEFAULT_CAPACITY = 8
    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity: int = DEFAULT_CAPACITY):
        if capacity <= 0:
            raise ValueError("Initial capacity must be greater than zero.")
        self._buckets = [None] * capacity
        self._size: int = 0

    def _hash(self, key) -> int:
        return hash(key) % len(self._buckets)

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty hash table"

        lines = []
        for index, head in enumerate(self._buckets):
            if head is not None:
                chain = []
                current = head
                while current is not None:
                    chain.append(f"({current.key}: {current.value})")
                    current = current.next
                lines.append(f"Bucket {index}: " + " -> ".join(chain))

        return "\n".join(lines)