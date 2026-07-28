from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def merge_sort(data: Sequence[T]) -> List[T]:
    if len(data) <= 1:
        return list(data)

    mid = len(data) // 2
    left = data[:mid]
    right = data[mid:]

    return _merge(merge_sort(left), merge_sort(right))


def _merge(left: List[T], right: List[T]) -> List[T]:
    result: List[T] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
