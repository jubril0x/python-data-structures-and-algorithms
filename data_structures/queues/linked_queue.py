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

    def enqueue(self, element) -> None:
        new_node = Node(element)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")

        node_to_remove = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        node_to_remove.next = None
        self.size -= 1
        return node_to_remove.element

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek into an empty queue")
        return self.front.element