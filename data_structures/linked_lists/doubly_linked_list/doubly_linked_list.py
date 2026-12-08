class Node:
    """
    Represents a single node ina doubly linked list, storing an elements with its pointers to both next and previous nodes
    """
    def __init__(self, element):
        self.element = element
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size: int = 0