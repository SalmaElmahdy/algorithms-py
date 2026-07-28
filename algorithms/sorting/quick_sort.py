from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def quick_sort(data: Sequence[T]) -> List[T]:
    items = list(data)
    _sort(items, 0, len(items) - 1)
    return items


def _sort(items: List[T], lo: int, hi: int) -> None:
    if lo >= hi:
        return

    p = _partition(items, lo, hi)
    _sort(items, lo, p - 1)
    _sort(items, p + 1, hi)


def _partition(items: List[T], lo: int, hi: int) -> int:
    pivot = items[hi]

    i = lo
    for j in range(lo, hi):
        if items[j] <= pivot:
            items[i], items[j] = items[j], items[i]
            i += 1

    items[i], items[hi] = items[hi], items[i]
    return i
