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

    def test_dequeue(self):
        for queue in self.queues:
            with self.subTest(queue=type(queue).__name__):
                queue.enqueue(10)
                queue.enqueue(20)
                queue.enqueue(30)

                self.assertEqual(queue.dequeue(), 10)
                self.assertEqual(queue.peek(), 20)
                self.assertEqual(len(queue), 2)

                self.assertEqual(queue.dequeue(), 20)
                self.assertEqual(queue.dequeue(), 30)

                self.assertTrue(queue.is_empty())
                self.assertEqual(len(queue), 0)
                self.assertEqual(str(queue), "Empty queue")

                # Verifing that queue recovers cleanly after draining completely
                queue.enqueue(99)
                self.assertEqual(queue.peek(), 99)
                self.assertEqual(len(queue), 1)

    def test_empty_queue_exceptions(self):
        for queue in self.queues:
            with self.subTest(queue=type(queue).__name__):
                with self.assertRaises(IndexError):
                    queue.dequeue()

                with self.assertRaises(IndexError):
                    queue.peek()

                queue.enqueue(42)
                queue.dequeue()
                with self.assertRaises(IndexError):
                    queue.dequeue()

    def test_array_queue_wrap_around_and_resize(self):
        aq = ArrayQueue()
        # Filling 6 of 8 slots, then dequeueing 4 so _front advances to index 4
        for i in range(6):
            aq.enqueue(i)
        for i in range(4):
            self.assertEqual(aq.dequeue(), i)

        # Enqueueing 4 more items (6..9): wraps around indices 0 and 1 without resizing
        for i in range(6, 10):
            aq.enqueue(i)

        self.assertEqual(aq._front, 4)
        self.assertEqual(len(aq._data), ArrayQueue.DEFAULT_CAPACITY)
        self.assertEqual(str(aq), "Front -> 4 -> 5 -> 6 -> 7 -> 8 -> 9")

        # Enqueueing 3 more items (10..12) to exceed capacity 8 and trigger _resize(16)
        for i in range(10, 13):
            aq.enqueue(i)

        self.assertEqual(len(aq._data), 16)
        self.assertEqual(aq._front, 0)
        self.assertEqual(len(aq), 9)
        self.assertEqual(str(aq), "Front -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10 -> 11 -> 12")

    def test_linked_queue_pointer_cleanup(self):
        lq = LinkedQueue()
        lq.enqueue(10)
        lq.enqueue(20)

        first_node = lq.front
        self.assertEqual(lq.dequeue(), 10)
        self.assertIsNone(first_node.next)
        self.assertEqual(lq.front.element, 20)
        self.assertEqual(lq.rear.element, 20)

        self.assertEqual(lq.dequeue(), 20)
        self.assertIsNone(lq.front)
        self.assertIsNone(lq.rear)


if __name__ == "__main__":
    unittest.main()