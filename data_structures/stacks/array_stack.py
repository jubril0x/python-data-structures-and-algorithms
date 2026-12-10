class ArrayStack:
    """
    A LIFO (Last-In, First-Out) stack backed by a dynamic Python list
    Its time complexity is O(1) for push and O(1) pop/peek operations
    """
    def __init__(self):
        self._items = []

    def __len__(self) -> int:
        return len(self._items)

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def push(self, element) -> None:
        self._items.append(element)

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack!")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek into an empty stack!")
        return self._items[-1]

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty stack"

        elements = [str(item) for item in reversed(self._items)]
        return "Top -> " + " -> ".join(elements)