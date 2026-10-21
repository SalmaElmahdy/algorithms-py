from __future__ import annotations

from typing import Generic, Iterable, Iterator, TypeVar

from algorithms.data_structures.linked_list import LinkedList

T = TypeVar("T")


# First in, first out (FIFO). Built on LinkedList: enqueue appends at the tail and
# dequeue removes from the head, both O(1). (A Python list would make dequeue O(n),
# because list.pop(0) shifts every remaining element left.)
class Queue(Generic[T]):
    # Starts empty, then enqueues each item from items in order (the first one is at the front).
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._items: LinkedList[T] = LinkedList()
        for item in items:
            self.enqueue(item)

    # Adds value at the back. O(1).
    def enqueue(self, value: T) -> None:
        self._items.append(value)

    # Removes and returns the front value. O(1). Raises IndexError if empty.
    def dequeue(self) -> T:
        if not self._items:
            raise IndexError("dequeue from empty queue")
        return self._items.pop_front()

    # The front value, without removing it. Raises IndexError if empty.
    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek from empty queue")
        return self._items.peek_front()

    # True when the queue holds nothing.
    def is_empty(self) -> bool:
        return not self._items

    # Enables len(q).
    def __len__(self) -> int:
        return len(self._items)

    # Enables for value in q: yields from front to back (the order dequeue would return them).
    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    # Shows the queue front to back, e.g. Queue([1, 2, 3]) where 1 is next out.
    def __repr__(self) -> str:
        return f"Queue({list(self)!r})"
