class Node:
    """
    This represents a single node in a linked queue
    """
    def __init__(self, element):
        self.element = element
        self.next = None


class LinkedQueue:
    """
    A FIFO (First-In, First-Out) queue implemented using a singly linked node chain
    """
    def __init__(self):
        self.front = None
        self.rear = None
        self.size: int = 0

    def __len__(self) -> int:
        return self.size

    def is_empty(self) -> bool:
        return self.size == 0

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty queue"

        elements = []
        current = self.front
        while current is not None:
            elements.append(str(current.element))
            current = current.next

        return "Front -> " + " -> ".join(elements)