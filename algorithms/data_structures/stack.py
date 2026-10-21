from __future__ import annotations

from typing import Generic, Iterable, Iterator, TypeVar

from algorithms.data_structures.linked_list import LinkedList

T = TypeVar("T")


# Last in, first out (LIFO). Built on LinkedList with the top of the stack at
# the head, so push and pop both touch only the front: O(1).
class Stack(Generic[T]):
    # Starts empty, then pushes each item from items in order (the last one ends up on top).
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._items: LinkedList[T] = LinkedList()
        for item in items:
            self.push(item)

    # Puts value on top. O(1).
    def push(self, value: T) -> None:
        self._items.prepend(value)

    # Removes and returns the top value. O(1). Raises IndexError if empty.
    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop_front()

    # The top value, without removing it. Raises IndexError if empty.
    def peek(self) -> T:
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items.peek_front()

    # True when there is nothing on the stack.
    def is_empty(self) -> bool:
        return not self._items

    # Enables len(s).
    def __len__(self) -> int:
        return len(self._items)

    # Enables for value in s: yields from top to bottom (the order pop would return them).
    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    # Shows the stack bottom to top, e.g. Stack([1, 2, 3]) where 3 is on top.
    def __repr__(self) -> str:
        return f"Stack({list(self)[::-1]!r})"
