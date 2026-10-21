"""Tests for the sorting algorithms.

Run with either:
    python -m pytest        (if pytest is installed)
    python -m unittest      (standard library, no dependencies)
"""

import random
import unittest

from algorithms.sorting import bubble_sort, merge_sort, quick_sort, selection_sort

SORTERS = [bubble_sort, merge_sort, quick_sort, selection_sort]


class ByRank:

    def __init__(self, rank, tag):
        self.rank = rank
        self.tag = tag

    def __le__(self, other):
        return self.rank <= other.rank

    def __eq__(self, other):
        return (self.rank, self.tag) == (other.rank, other.tag)

    def __repr__(self):
        return f"ByRank({self.rank}, {self.tag!r})"


class TestSorting(unittest.TestCase):
    def test_empty(self):
        for sort in SORTERS:
            self.assertEqual(sort([]), [])

    def test_single(self):
        for sort in SORTERS:
            self.assertEqual(sort([42]), [42])

    def test_already_sorted(self):
        data = [1, 2, 3, 4, 5]
        for sort in SORTERS:
            self.assertEqual(sort(data), [1, 2, 3, 4, 5])

    def test_reverse_sorted(self):
        data = [5, 4, 3, 2, 1]
        for sort in SORTERS:
            self.assertEqual(sort(data), [1, 2, 3, 4, 5])

    def test_duplicates(self):
        data = [3, 1, 2, 3, 1, 2, 3]
        for sort in SORTERS:
            self.assertEqual(sort(data), sorted(data))

    def test_negatives_and_zero(self):
        data = [0, -3, 5, -1, 2, -3, 0]
        for sort in SORTERS:
            self.assertEqual(sort(data), sorted(data))

    def test_strings(self):
        words = ["pear", "fig", "apple", "kiwi", "banana"]
        for sort in SORTERS:
            self.assertEqual(sort(words), sorted(words))

    def test_does_not_mutate_input(self):
        for sort in SORTERS:
            data = [4, 2, 7, 1]
            sort(data)
            self.assertEqual(data, [4, 2, 7, 1])

    def test_randomized_matches_builtin(self):
        rng = random.Random(0)
        for _ in range(200):
            n = rng.randint(0, 100)
            data = [rng.randint(-50, 50) for _ in range(n)]
            expected = sorted(data)
            for sort in SORTERS:
                self.assertEqual(sort(data), expected)

    def test_stable_sorts_keep_tie_order(self):
        items = [
            ByRank(1, "a"),
            ByRank(1, "b"),
            ByRank(0, "c"),
            ByRank(1, "d"),
            ByRank(0, "e"),
        ]
        expected = [
            ByRank(0, "c"),
            ByRank(0, "e"),
            ByRank(1, "a"),
            ByRank(1, "b"),
            ByRank(1, "d"),
        ]
        for sort in [merge_sort, bubble_sort]:
            self.assertEqual(sort(items), expected)

    def test_selection_sort_is_not_stable(self):
        items = [ByRank(1, "a"), ByRank(1, "b"), ByRank(0, "c")]
        result = selection_sort(items)
        self.assertEqual(result, [ByRank(0, "c"), ByRank(1, "b"), ByRank(1, "a")])

    def test_accepts_any_sequence(self):
        for sort in SORTERS:
            self.assertEqual(sort((3, 1, 2)), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
