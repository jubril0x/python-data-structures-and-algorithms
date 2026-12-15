import unittest
from data_structures.queues.array_queue import ArrayQueue
from data_structures.queues.linked_queue import LinkedQueue


class TestQueues(unittest.TestCase):

    def setUp(self):
        self.queues = [ArrayQueue(), LinkedQueue()]

    def test_initialization(self):
        for queue in self.queues:
            with self.subTest(queue=type(queue).__name__):
                self.assertTrue(queue.is_empty())
                self.assertEqual(len(queue), 0)
                self.assertEqual(str(queue), "Empty queue")

    def test_enqueue_and_peek(self):
        for queue in self.queues:
            with self.subTest(queue=type(queue).__name__):
                queue.enqueue(10)
                self.assertFalse(queue.is_empty())
                self.assertEqual(len(queue), 1)
                self.assertEqual(queue.peek(), 10)

                queue.enqueue(20)
                queue.enqueue(30)
                self.assertEqual(len(queue), 3)
                # FIFO: peek() must still return the first element enqueued (10)
                self.assertEqual(queue.peek(), 10)
                self.assertEqual(str(queue), "Front -> 10 -> 20 -> 30")