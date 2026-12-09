import unittest
from data_structures.linked_lists.doubly_linked_list.doubly_linked_list import DoublyLinkedList


class TestDoublyLinkedList(unittest.TestCase):

    def setUp(self):
        self.dll = DoublyLinkedList()

    def test_initialization(self):
        self.assertIsNone(self.dll.head)
        self.assertIsNone(self.dll.tail)
        self.assertEqual(len(self.dll), 0)
        self.assertEqual(str(self.dll), "Empty list")

    def test_add_first(self):
        self.dll.addFirst(10)
        self.assertEqual(self.dll.head.element, 10)
        self.assertEqual(self.dll.tail.element, 10)
        self.assertIsNone(self.dll.head.prev)
        self.assertIsNone(self.dll.tail.next)
        self.assertEqual(len(self.dll), 1)

        self.dll.addFirst(5)
        self.assertEqual(self.dll.head.element, 5)
        self.assertEqual(self.dll.tail.element, 10)
        self.assertIsNone(self.dll.head.prev)
        self.assertEqual(self.dll.head.next, self.dll.tail)
        self.assertEqual(self.dll.tail.prev, self.dll.head)
        self.assertIsNone(self.dll.tail.next)
        self.assertEqual(len(self.dll), 2)
        self.assertEqual(str(self.dll), "5<->10")

    def test_add_last(self):
        self.dll.addLast(10)
        self.assertEqual(self.dll.head.element, 10)
        self.assertEqual(self.dll.tail.element, 10)
        self.assertIsNone(self.dll.head.prev)
        self.assertIsNone(self.dll.tail.next)

        self.dll.addLast(20)
        self.assertEqual(self.dll.head.element, 10)
        self.assertEqual(self.dll.tail.element, 20)
        self.assertIsNone(self.dll.head.prev)
        self.assertEqual(self.dll.head.next, self.dll.tail)
        self.assertEqual(self.dll.tail.prev, self.dll.head)
        self.assertIsNone(self.dll.tail.next)
        self.assertEqual(len(self.dll), 2)
        self.assertEqual(str(self.dll), "10<->20")

    def test_add_at_position(self):
        self.dll.addLast(10)
        self.dll.addLast(30)

        # Insert at middle position
        self.dll.addAtPosition(2, 20)
        self.assertEqual(str(self.dll), "10<->20<->30")
        self.assertEqual(len(self.dll), 3)

        # Verify bidirectional pointers around the middle node
        middle = self.dll.head.next
        self.assertEqual(middle.element, 20)
        self.assertEqual(middle.prev, self.dll.head)
        self.assertEqual(middle.next, self.dll.tail)
        self.assertEqual(self.dll.tail.prev, middle)

        # Insert at head (position 1) and tail (position size + 1)
        self.dll.addAtPosition(1, 5)
        self.dll.addAtPosition(5, 40)
        self.assertEqual(str(self.dll), "5<->10<->20<->30<->40")
        self.assertEqual(self.dll.head.element, 5)
        self.assertEqual(self.dll.tail.element, 40)
        self.assertEqual(self.dll.tail.prev.element, 30)

    def test_add_at_position_invalid(self):
        with self.assertRaises(IndexError):
            self.dll.addAtPosition(0, 99)

        with self.assertRaises(IndexError):
            self.dll.addAtPosition(2, 99)

    def test_remove_first(self):
        self.dll.addLast(10)
        self.dll.addLast(20)

        removed = self.dll.removeFirst()
        self.assertEqual(removed, 10)
        self.assertEqual(self.dll.head.element, 20)
        self.assertIsNone(self.dll.head.prev)
        self.assertEqual(len(self.dll), 1)

        # Remove last remaining element
        removed_last = self.dll.removeFirst()
        self.assertEqual(removed_last, 20)
        self.assertIsNone(self.dll.head)
        self.assertIsNone(self.dll.tail)
        self.assertEqual(len(self.dll), 0)

    def test_remove_last(self):
        self.dll.addLast(10)
        self.dll.addLast(20)

        removed = self.dll.removeLast()
        self.assertEqual(removed, 20)
        self.assertEqual(self.dll.tail.element, 10)
        self.assertIsNone(self.dll.tail.next)
        self.assertEqual(len(self.dll), 1)

        # Remove last remaining element
        removed_last = self.dll.removeLast()
        self.assertEqual(removed_last, 10)
        self.assertIsNone(self.dll.head)
        self.assertIsNone(self.dll.tail)
        self.assertEqual(len(self.dll), 0)

    def test_remove_at_position(self):
        self.dll.addLast(10)
        self.dll.addLast(20)
        self.dll.addLast(30)

        # Remove middle element
        removed = self.dll.removeAtPosition(2)
        self.assertEqual(removed, 20)
        self.assertEqual(str(self.dll), "10<->30")
        self.assertEqual(self.dll.head.next, self.dll.tail)
        self.assertEqual(self.dll.tail.prev, self.dll.head)
        self.assertEqual(len(self.dll), 2)

    def test_remove_from_empty_list(self):
        with self.assertRaises(IndexError):
            self.dll.removeFirst()

        with self.assertRaises(IndexError):
            self.dll.removeLast()

    def test_remove_at_position_invalid(self):
        self.dll.addLast(10)
        with self.assertRaises(IndexError):
            self.dll.removeAtPosition(0)

        with self.assertRaises(IndexError):
            self.dll.removeAtPosition(5)


if __name__ == "__main__":
    unittest.main()