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