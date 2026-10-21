from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


# Repeatedly swaps neighbouring items that are out of order, so each pass moves
# the largest remaining item to the end. Stops early once a pass makes no swaps.
# It takes O(n²) time in general, but only O(n) on a list that is already sorted.
# It is stable: it only swaps neighbours, so equal items keep their original order.
def bubble_sort(data: Sequence[T]) -> List[T]:
    items = list(data)
    n = len(items)

    for end in range(n - 1, 0, -1):
        swapped = False
        for j in range(end):
            if items[j] <= items[j + 1]:
                continue
            items[j], items[j + 1] = items[j + 1], items[j]
            swapped = True
        if not swapped:
            break

    return items
