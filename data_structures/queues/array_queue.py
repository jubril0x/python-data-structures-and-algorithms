class ArrayQueue:
    """
    A FIFO (First-In, First-Out) queue backed by a circular dynamic array.
    It uses modulo arithmetic to achieve O(1) amortized enqueue and dequeue
    without shifting elements in memory.
    """
    DEFAULT_CAPACITY = 8

    def __init__(self):
        self._data = [None] * ArrayQueue.DEFAULT_CAPACITY
        self._size: int = 0
        self._front: int = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty queue"

        elements = []
        for i in range(self._size):
            index = (self._front + i) % len(self._data)
            elements.append(str(self._data[index]))

        return "Front -> " + " -> ".join(elements)

    def enqueue(self, element) -> None:
        if self._size == len(self._data):
            self._resize(2 * len(self._data))

        avail = (self._front + self._size) % len(self._data)
        self._data[avail] = element
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")

        element = self._data[self._front]
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return element

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek into an empty queue")
        return self._data[self._front]

    def _resize(self, capacity: int) -> None:
        old_data = self._data
        self._data = [None] * capacity
        walk = self._front

        for i in range(self._size):
            self._data[i] = old_data[walk]
            walk = (walk + 1) % len(old_data)

        self._front = 0