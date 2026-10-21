import unittest

from algorithms.data_structures import LinkedList, Queue, Stack


class TestLinkedList(unittest.TestCase):
    def test_empty(self):
        lst = LinkedList()
        self.assertEqual(len(lst), 0)
        self.assertEqual(list(lst), [])
        self.assertFalse(lst)

    def test_append_and_prepend(self):
        lst = LinkedList([2, 3])
        lst.prepend(1)
        lst.append(4)
        self.assertEqual(list(lst), [1, 2, 3, 4])
        self.assertEqual(lst.peek_front(), 1)
        self.assertEqual(lst.peek_back(), 4)

    def test_prepend_into_empty_sets_tail(self):
        lst = LinkedList()
        lst.prepend("a")
        lst.append("b")
        self.assertEqual(list(lst), ["a", "b"])

    def test_insert(self):
        lst = LinkedList([1, 3])
        lst.insert(1, 2)
        lst.insert(0, 0)
        lst.insert(4, 4)
        self.assertEqual(list(lst), [0, 1, 2, 3, 4])
        self.assertEqual(lst.peek_back(), 4)
        with self.assertRaises(IndexError):
            lst.insert(6, 99)

    def test_pop_front_and_back(self):
        lst = LinkedList([1, 2, 3])
        self.assertEqual(lst.pop_front(), 1)
        self.assertEqual(lst.pop_back(), 3)
        self.assertEqual(lst.pop_back(), 2)
        self.assertEqual(len(lst), 0)
        with self.assertRaises(IndexError):
            lst.pop_front()
        with self.assertRaises(IndexError):
            lst.pop_back()

    def test_pop_back_updates_tail(self):
        lst = LinkedList([1, 2, 3])
        lst.pop_back()
        lst.append(9)
        self.assertEqual(list(lst), [1, 2, 9])

    def test_remove(self):
        lst = LinkedList([1, 2, 3, 2])
        lst.remove(2)
        self.assertEqual(list(lst), [1, 3, 2])
        lst.remove(1)
        self.assertEqual(list(lst), [3, 2])
        with self.assertRaises(ValueError):
            lst.remove(42)

    def test_remove_tail_updates_tail(self):
        lst = LinkedList([1, 2, 3])
        lst.remove(3)
        lst.append(4)
        self.assertEqual(list(lst), [1, 2, 4])

    def test_remove_only_item(self):
        lst = LinkedList([1])
        lst.remove(1)
        self.assertEqual(list(lst), [])
        lst.append(2)
        self.assertEqual(list(lst), [2])

    def test_indexing(self):
        lst = LinkedList(["a", "b", "c"])
        self.assertEqual(lst[0], "a")
        self.assertEqual(lst[-1], "c")
        lst[1] = "B"
        self.assertEqual(list(lst), ["a", "B", "c"])
        self.assertEqual(lst.index("c"), 2)
        with self.assertRaises(IndexError):
            lst[3]
        with self.assertRaises(ValueError):
            lst.index("z")

    def test_contains(self):
        lst = LinkedList([1, 2, 3])
        self.assertIn(2, lst)
        self.assertNotIn(5, lst)

    def test_reverse(self):
        lst = LinkedList([1, 2, 3, 4])
        lst.reverse()
        self.assertEqual(list(lst), [4, 3, 2, 1])
        self.assertEqual(lst.peek_front(), 4)
        self.assertEqual(lst.peek_back(), 1)
        lst.append(0)
        self.assertEqual(list(lst), [4, 3, 2, 1, 0])

    def test_reverse_empty_and_single(self):
        empty = LinkedList()
        empty.reverse()
        self.assertEqual(list(empty), [])
        single = LinkedList([1])
        single.reverse()
        self.assertEqual(list(single), [1])

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            LinkedList().peek_front()
        with self.assertRaises(IndexError):
            LinkedList().peek_back()

    def test_repr(self):
        self.assertEqual(repr(LinkedList([1, 2])), "LinkedList([1 -> 2])")


class TestStack(unittest.TestCase):
    def test_lifo_order(self):
        s = Stack()
        for i in range(5):
            s.push(i)
        self.assertEqual([s.pop() for _ in range(5)], [4, 3, 2, 1, 0])
        self.assertTrue(s.is_empty())

    def test_peek_does_not_remove(self):
        s = Stack([1, 2])
        self.assertEqual(s.peek(), 2)
        self.assertEqual(len(s), 2)

    def test_empty_raises(self):
        s = Stack()
        with self.assertRaises(IndexError):
            s.pop()
        with self.assertRaises(IndexError):
            s.peek()

    def test_iter_and_repr(self):
        s = Stack([1, 2, 3])
        self.assertEqual(list(s), [3, 2, 1])
        self.assertEqual(repr(s), "Stack([1, 2, 3])")


class TestQueue(unittest.TestCase):
    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        self.assertEqual([q.dequeue() for _ in range(5)], [0, 1, 2, 3, 4])
        self.assertTrue(q.is_empty())

    def test_interleaved(self):
        q = Queue([1, 2])
        self.assertEqual(q.dequeue(), 1)
        q.enqueue(3)
        self.assertEqual(q.dequeue(), 2)
        self.assertEqual(q.dequeue(), 3)
        q.enqueue(4)
        self.assertEqual(q.peek(), 4)

    def test_empty_raises(self):
        q = Queue()
        with self.assertRaises(IndexError):
            q.dequeue()
        with self.assertRaises(IndexError):
            q.peek()

    def test_iter_and_repr(self):
        q = Queue([1, 2, 3])
        self.assertEqual(list(q), [1, 2, 3])
        self.assertEqual(repr(q), "Queue([1, 2, 3])")


if __name__ == "__main__":
    unittest.main()
