from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


# Finds the smallest item in the unsorted part and swaps it to the front,
# then repeats on the rest of the list.
# It always takes O(n²) time, even on sorted input, because it scans the whole rest of the list every time.
# It makes at most n−1 swaps, so it's useful when writing to memory is expensive.
# It is not stable: a swap can jump an item over another item with the same value. The demo shows 2a and 2c ending up in the wrong order.
def selection_sort(data: Sequence[T]) -> List[T]:
    items = list(data)
    n = len(items)

    for i in range(n - 1):
        smallest = i
        for j in range(i + 1, n):
            if not items[smallest] <= items[j]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]

    return items
