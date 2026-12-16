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
            raise ValueError("Initial capacity must be greater than zero")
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

    def put(self, key, value) -> None:
        index = self._hash(key)
        current = self._buckets[index]

        # Update existing key if already present in the bucket's chain
        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        # Otherwise prepend new node at the head of the chain in O(1)
        new_node = HashNode(key, value)
        new_node.next = self._buckets[index]
        self._buckets[index] = new_node
        self._size += 1

        if self._size / len(self._buckets) > HashTable.LOAD_FACTOR_THRESHOLD:
            self._resize(2 * len(self._buckets))

    def get(self, key):
        index = self._hash(key)
        current = self._buckets[index]

        while current is not None:
            if current.key == key:
                return current.value
            current = current.next

        raise KeyError(f"Key not found: {key!r}")

    def remove(self, key):
        index = self._hash(key)
        current = self._buckets[index]
        prev = None

        while current is not None:
            if current.key == key:
                if prev is None:
                    self._buckets[index] = current.next
                else:
                    prev.next = current.next

                current.next = None
                self._size -= 1
                return current.value

            prev = current
            current = current.next

        raise KeyError(f"Key not found: {key!r}")

    def contains(self, key) -> bool:
        index = self._hash(key)
        current = self._buckets[index]

        while current is not None:
            if current.key == key:
                return True
            current = current.next

        return False

    def _resize(self, new_capacity: int) -> None:
        old_buckets = self._buckets
        self._buckets = [None] * new_capacity
        self._size = 0

        for head in old_buckets:
            current = head
            while current is not None:
                self.put(current.key, current.value)
                current = current.next