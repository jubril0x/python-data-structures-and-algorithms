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

    def __len__(self):
        # This is a helper method to show the total amount of element in the linked list
        return self.size

    def __str__(self):
        # This is a helper method to print out all element in the linked list
        if self.head is None:
            return "Empty list"

        result = ""
        current = self.head
        while current:
            result += str(current.element)
            if current.next:
                result += "<->"
            current = current.next

        return result

    def addFirst(self, element):
        new_node = Node(element)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        self.size += 1

    def addLast(self, element):
        new_node = Node(element)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def addAtPosition(self, position: int, element):
        if position < 1 or position > self.size + 1:
            raise IndexError("Position is invalid")

        if position == 1:
            self.addFirst(element)
            return

        if position == self.size + 1:
            self.addLast(element)
            return

        new_node = Node(element)
        current = self.head
        index = 1

        while index != position:
            index += 1
            current = current.next

        prev_node = current.prev
        prev_node.next = new_node
        new_node.prev = prev_node
        new_node.next = current
        current.prev = new_node

        self.size += 1

    def removeFirst(self):
        if self.head is None:
            raise IndexError("Cannot remove from an empty list")

        node_to_remove = self.head

        if self.head.next is None:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
            node_to_remove.next = None

        self.size -= 1
        return node_to_remove.element

    def removeLast(self):
        if self.tail is None:
            raise IndexError("Cannot remove from an empty list!")

        node_to_remove = self.tail

        if self.head.next is None:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
            node_to_remove.prev = None

        self.size -= 1
        return node_to_remove.element

    def removeAtPosition(self, position: int):
        if position < 1 or position > self.size:
            raise IndexError("Invalid position")

        if position == 1:
            return self.removeFirst()

        if position == self.size:
            return self.removeLast()

        current = self.head
        index = 1

        while index != position:
            index += 1
            current = current.next

        current.prev.next = current.next
        current.next.prev = current.prev
        current.prev = None
        current.next = None

        self.size -= 1
        return current.element