class Node:
    """
    Represents a single node in a linked stack
    """
    def __init__(self, element):
        self.element = element
        self.next = None


class LinkedStack:
    """
    A LIFO (Last-In First-Out) stack implemented using a singly linked node chain.
    """
    def __init__(self):
        self.top = None
        self.size: int = 0

    def __len__(self) -> int:
        return self.size

    def is_empty(self) -> bool:
        return self.size == 0

    def __str__(self) -> str:
        if self.is_empty():
            return "Empty stack"

        elements = []
        current = self.top
        while current is not None:
            elements.append(str(current.element))
            current = current.next

        return "Top -> " + " -> ".join(elements)

    def push(self, element) -> None:
        new_node = Node(element)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack!")

        node_to_remove = self.top
        self.top = self.top.next
        node_to_remove.next = None
        self.size -= 1
        return node_to_remove.element

    def peek(self):
        if self.is_empty():
            raise IndexError("Cannot peek into an empty stack!")
        return self.top.element