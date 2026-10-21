"""Runnable demo: compare the sorting algorithms.

Run with:
    python demo.py
"""

from __future__ import annotations

import random
import time
from typing import Callable, List, Sequence

from algorithms.sorting import bubble_sort, merge_sort, quick_sort, selection_sort


def _time(fn: Callable[[Sequence[int]], List[int]], data: Sequence[int]) -> float:
    start = time.perf_counter()
    fn(data)
    return (time.perf_counter() - start) * 1000  # milliseconds


def correctness_demo() -> None:
    print("== Correctness ==")
    data = [5, 2, 9, 2, 7, 1, 8, 3, 2, 6]
    print(f"input       : {data}")
    print(f"merge_sort  : {merge_sort(data)}")
    print(f"quick_sort  : {quick_sort(data)}")
    print(f"bubble_sort : {bubble_sort(data)}")
    print(f"selection   : {selection_sort(data)}")

    words = ["pear", "fig", "apple", "kiwi", "banana"]
    print(f"strings     : {merge_sort(words)}")

    # The input is never mutated by either function.
    assert data == [5, 2, 9, 2, 7, 1, 8, 3, 2, 6]
    print("input left unmodified: OK")
    print()


class Card:
    """Compares by value only, so cards with the same value are genuine ties."""

    def __init__(self, value: int, tag: str) -> None:
        self.value = value
        self.tag = tag

    def __le__(self, other: "Card") -> bool:
        return self.value <= other.value

    def __repr__(self) -> str:
        return f"{self.value}{self.tag}"


def stability_demo() -> None:
    print("== Stability ==")
    # Sort cards by value only; watch what happens to the tags of equal values.
    cards = [Card(2, "a"), Card(1, "b"), Card(2, "c"), Card(1, "d"), Card(2, "e")]
    print(f"input       : {cards}")
    print(f"merge_sort  : {merge_sort(cards)}   (stable: ties keep order)")
    print(f"quick_sort  : {quick_sort(cards)}   (not stable: order may change)")
    print(f"bubble_sort : {bubble_sort(cards)}   (stable: only adjacent swaps)")
    print(f"selection   : {selection_sort(cards)}   (not stable: long-distance swaps)")
    print()


def performance_demo() -> None:
    print("== Performance (milliseconds, lower is better) ==")
    sizes = [1_000, 10_000, 50_000]
    print(f"{'n':>8} | {'merge_sort':>12} | {'quick_sort':>12} | {'sorted()':>12}")
    print("-" * 54)
    for n in sizes:
        data = [random.randint(0, n) for _ in range(n)]
        m = _time(merge_sort, data)
        q = _time(quick_sort, data)
        b = _time(sorted, data)
        print(f"{n:>8} | {m:>12.2f} | {q:>12.2f} | {b:>12.2f}")
    print()
    print("Note: Python's built-in sorted() (Timsort) is C-optimized, so it")
    print("wins in wall-clock time. The point here is the shape of the growth.")


def quadratic_demo() -> None:
    print("== O(n^2) sorts vs. O(n log n) sorts (milliseconds) ==")
    sizes = [250, 500, 1_000, 2_000]
    print(f"{'n':>8} | {'bubble':>10} | {'selection':>10} | {'merge':>10} | {'quick':>10}")
    print("-" * 60)
    for n in sizes:
        data = [random.randint(0, n) for _ in range(n)]
        times = [_time(fn, data) for fn in (bubble_sort, selection_sort, merge_sort, quick_sort)]
        print(f"{n:>8} | " + " | ".join(f"{t:>10.2f}" for t in times))
    print()
    print("Doubling n roughly quadruples bubble/selection time: that is O(n^2).")
    already_sorted = list(range(2_000))
    print(f"bubble_sort on already-sorted n=2000: {_time(bubble_sort, already_sorted):.2f} ms"
          " (early exit makes this O(n))")
    print()


def main() -> None:
    random.seed(42)
    correctness_demo()
    stability_demo()
    quadratic_demo()
    performance_demo()


if __name__ == "__main__":
    main()
