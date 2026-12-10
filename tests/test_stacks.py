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