import sys
import unittest

from algorithms.recursion import (
    factorial,
    factorial_loop,
    factorial_tail,
    factorial_trampolined,
    fibonacci,
    fibonacci_memo,
    fibonacci_tail,
    flatten,
    list_sum,
    list_sum_tail,
    power,
)

FACTORIALS = [factorial, factorial_tail, factorial_loop, factorial_trampolined]
FIBONACCIS = [fibonacci, fibonacci_memo, fibonacci_tail]


class TestRecursion(unittest.TestCase):
    def test_factorial_small_values(self):
        for fn in FACTORIALS:
            self.assertEqual([fn(n) for n in range(6)], [1, 1, 2, 6, 24, 120])

    def test_factorial_rejects_negative(self):
        for fn in FACTORIALS:
            with self.assertRaises(ValueError):
                fn(-1)

    def test_fibonacci_small_values(self):
        for fn in FIBONACCIS:
            self.assertEqual([fn(n) for n in range(10)], [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])

    def test_fibonacci_large_value(self):
        self.assertEqual(fibonacci_memo(90), 2880067194370816120)
        self.assertEqual(fibonacci_tail(90), 2880067194370816120)

    def test_fibonacci_memo_is_independent_between_calls(self):
        self.assertEqual(fibonacci_memo(10), 55)
        self.assertEqual(fibonacci_memo(5), 5)

    def test_list_sum(self):
        for fn in [list_sum, list_sum_tail]:
            self.assertEqual(fn([]), 0)
            self.assertEqual(fn([4, -1, 7]), 10)

    def test_power(self):
        self.assertEqual(power(2, 0), 1)
        self.assertEqual(power(2, 10), 1024)
        self.assertEqual(power(3, 13), 3 ** 13)
        with self.assertRaises(ValueError):
            power(2, -1)

    def test_flatten(self):
        self.assertEqual(flatten([1, [2, [3, [4]], 5], (6,), []]), [1, 2, 3, 4, 5, 6])


class TestTailRecursion(unittest.TestCase):
    def test_python_does_not_eliminate_tail_calls(self):
        with self.assertRaises(RecursionError):
            factorial_tail(sys.getrecursionlimit() + 100)

    def test_loop_and_trampoline_handle_deep_input(self):
        n = sys.getrecursionlimit() + 100
        self.assertEqual(factorial_trampolined(n), factorial_loop(n))


if __name__ == "__main__":
    unittest.main()
