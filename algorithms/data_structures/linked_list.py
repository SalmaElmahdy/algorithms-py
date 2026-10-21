from __future__ import annotations

from typing import Generic, Iterable, Iterator, Optional, TypeVar

T = TypeVar("T")


# One link in the chain: a value plus a pointer to the next node (None at the end).
class Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T, next: Optional[Node[T]] = None) -> None:
        self.value = value
        self.next = next


# A singly linked list that tracks both head and tail, so adding at either end
# and removing from the front are O(1). Indexing and searching walk the chain: O(n).
class LinkedList(Generic[T]):
    # Starts empty, then appends each item from items in order.
    def __init__(self, items: Iterable[T] = ()) -> None:
        self._head: Optional[Node[T]] = None
        self._tail: Optional[Node[T]] = None
        self._size = 0
        for item in items:
            self.append(item)

    # Adds value at the front: the new node points at the old head. O(1).
    def prepend(self, value: T) -> None:
        self._head = Node(value, self._head)
        if self._tail is None:
            self._tail = self._head
        self._size += 1

    # Adds value at the back: the old tail points at the new node. O(1) thanks to _tail.
    def append(self, value: T) -> None:
        node = Node(value)
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    # Inserts value so it ends up at position index (0 = front, len = back). O(n).
    def insert(self, index: int, value: T) -> None:
        if not 0 <= index <= self._size:
            raise IndexError("index out of range")
        if index == 0:
            self.prepend(value)
        elif index == self._size:
            self.append(value)
        else:
            prev = self._node_at(index - 1)
            prev.next = Node(value, prev.next)
            self._size += 1

    # Removes and returns the first value by moving head one step forward. O(1).
    def pop_front(self) -> T:
        if self._head is None:
            raise IndexError("pop from empty list")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    # Removes and returns the last value. O(n): a singly linked list can't step
    # backwards, so it must walk from the head to find the node before the tail.
    def pop_back(self) -> T:
        if self._tail is None:
            raise IndexError("pop from empty list")
        if self._size == 1:
            return self.pop_front()
        prev = self._node_at(self._size - 2)
        value = self._tail.value
        prev.next = None
        self._tail = prev
        self._size -= 1
        return value

    # Unlinks the first node holding value by pointing its predecessor past it. O(n).
    # Raises ValueError if value is not in the list.
    def remove(self, value: T) -> None:
        prev: Optional[Node[T]] = None
        node = self._head
        while node is not None:
            if node.value == value:
                if prev is None:
                    self._head = node.next
                else:
                    prev.next = node.next
                if node is self._tail:
                    self._tail = prev
                self._size -= 1
                return
            prev, node = node, node.next
        raise ValueError(f"{value!r} not in list")

    # Returns the position of the first node holding value. O(n). Raises ValueError if missing.
    def index(self, value: T) -> int:
        for i, item in enumerate(self):
            if item == value:
                return i
        raise ValueError(f"{value!r} not in list")

    # Reverses the list in place by flipping every next pointer. O(n), O(1) extra space.
    def reverse(self) -> None:
        prev: Optional[Node[T]] = None
        node = self._head
        self._tail = node
        while node is not None:
            node.next, prev, node = prev, node, node.next
        self._head = prev

    # The first value, without removing it. Raises IndexError if empty.
    def peek_front(self) -> T:
        if self._head is None:
            raise IndexError("peek from empty list")
        return self._head.value

    # The last value, without removing it. Raises IndexError if empty.
    def peek_back(self) -> T:
        if self._tail is None:
            raise IndexError("peek from empty list")
        return self._tail.value

    # Walks index steps from the head. Supports negative indexes like a list.
    def _node_at(self, index: int) -> Node[T]:
        if index < 0:
            index += self._size
        if not 0 <= index < self._size:
            raise IndexError("index out of range")
        node = self._head
        for _ in range(index):
            node = node.next  # type: ignore[union-attr]
        return node  # type: ignore[return-value]

    # Enables lst[i]. O(n).
    def __getitem__(self, index: int) -> T:
        return self._node_at(index).value

    # Enables lst[i] = value. O(n).
    def __setitem__(self, index: int, value: T) -> None:
        self._node_at(index).value = value

    # Enables value in lst. O(n).
    def __contains__(self, value: object) -> bool:
        return any(item == value for item in self)

    # Enables len(lst): kept as a counter, so O(1).
    def __len__(self) -> int:
        return self._size

    # Enables for value in lst: follows next pointers from the head.
    def __iter__(self) -> Iterator[T]:
        node = self._head
        while node is not None:
            yield node.value
            node = node.next

    # Shows the chain, e.g. LinkedList([1 -> 2 -> 3]).
    def __repr__(self) -> str:
        return f"LinkedList([{' -> '.join(repr(v) for v in self)}])"
