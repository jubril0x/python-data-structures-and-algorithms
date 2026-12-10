import unittest
from data_structures.stacks.array_stack import ArrayStack
from data_structures.stacks.linked_stack import LinkedStack


class TestStacks(unittest.TestCase):

    def setUp(self):
        self.stacks = [ArrayStack(), LinkedStack()]

    def test_initialization(self):
        for stack in self.stacks:
            with self.subTest(stack=type(stack).__name__):
                self.assertTrue(stack.is_empty())
                self.assertEqual(len(stack), 0)
                self.assertEqual(str(stack), "Empty stack")

    def test_push_and_peek(self):
        for stack in self.stacks:
            with self.subTest(stack=type(stack).__name__):
                stack.push(10)
                self.assertFalse(stack.is_empty())
                self.assertEqual(len(stack), 1)
                self.assertEqual(stack.peek(), 10)

                stack.push(20)
                stack.push(30)
                self.assertEqual(len(stack), 3)
                self.assertEqual(stack.peek(), 30)
                self.assertEqual(str(stack), "Top -> 30 -> 20 -> 10")

    def test_pop(self):
        for stack in self.stacks:
            with self.subTest(stack=type(stack).__name__):
                stack.push(10)
                stack.push(20)
                stack.push(30)

                self.assertEqual(stack.pop(), 30)
                self.assertEqual(stack.peek(), 20)
                self.assertEqual(len(stack), 2)

                self.assertEqual(stack.pop(), 20)
                self.assertEqual(stack.pop(), 10)

                self.assertTrue(stack.is_empty())
                self.assertEqual(len(stack), 0)
                self.assertEqual(str(stack), "Empty stack")

    def test_empty_stack_exceptions(self):
        for stack in self.stacks:
            with self.subTest(stack=type(stack).__name__):
                with self.assertRaises(IndexError):
                    stack.pop()

                with self.assertRaises(IndexError):
                    stack.peek()

                # Verify underflow raises again after pushing and draining
                stack.push(99)
                stack.pop()
                with self.assertRaises(IndexError):
                    stack.pop()

    def test_linked_stack_pointer_cleanup(self):
        linked_stack = LinkedStack()
        linked_stack.push(10)
        linked_stack.push(20)

        top_node = linked_stack.top
        popped_value = linked_stack.pop()

        self.assertEqual(popped_value, 20)
        self.assertIsNone(top_node.next)
        self.assertEqual(linked_stack.top.element, 10)

        linked_stack.pop()
        self.assertIsNone(linked_stack.top)


if __name__ == "__main__":
    unittest.main()