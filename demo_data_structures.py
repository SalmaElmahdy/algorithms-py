"""Runnable demo: linked list, stack, and queue.

Run with:
    python demo_data_structures.py
"""

from __future__ import annotations

import time
from typing import List

from algorithms.data_structures import LinkedList, Queue, Stack


def linked_list_demo() -> None:
    print("== Linked list ==")
    lst = LinkedList([2, 3])
    print(f"start:          {lst}")
    lst.prepend(1)
    print(f"prepend(1):     {lst}")
    lst.append(5)
    print(f"append(5):      {lst}")
    lst.insert(3, 4)
    print(f"insert(3, 4):   {lst}")
    lst.remove(3)
    print(f"remove(3):      {lst}")
    lst.reverse()
    print(f"reverse():      {lst}")
    print()


def stack_demo() -> None:
    print("== Stack (LIFO): checking balanced brackets ==")
    pairs = {")": "(", "]": "[", "}": "{"}

    def balanced(text: str) -> bool:
        s: Stack[str] = Stack()
        for ch in text:
            if ch in "([{":
                s.push(ch)
            elif ch in pairs:
                if s.is_empty() or s.pop() != pairs[ch]:
                    return False
        return s.is_empty()

    for text in ["(a[b]{c})", "(]", "((x)", "{[()()]}"]:
        print(f"{text:>12} -> {'balanced' if balanced(text) else 'not balanced'}")
    print("Each closer must match the most recent unmatched opener: the top of the stack.")
    print()


def queue_demo() -> None:
    print("== Queue (FIFO): serving customers in arrival order ==")
    q: Queue[str] = Queue()
    for name in ["Ann", "Ben", "Cat"]:
        q.enqueue(name)
        print(f"arrives {name}:  {q}")
    while not q.is_empty():
        print(f"serve {q.dequeue()}:    {q}")
    print()


def timing_demo() -> None:
    print("== Why the queue uses a linked list, not list.pop(0) ==")
    print(f"{'n':>8} | {'list.pop(0)':>12} | {'Queue.dequeue':>13}")
    print("-" * 40)
    for n in [5_000, 10_000, 20_000]:
        items: List[int] = list(range(n))
        start = time.perf_counter()
        while items:
            items.pop(0)
        list_time = time.perf_counter() - start

        q = Queue(range(n))
        start = time.perf_counter()
        while not q.is_empty():
            q.dequeue()
        queue_time = time.perf_counter() - start
        print(f"{n:>8} | {list_time:>11.3f}s | {queue_time:>12.3f}s")
    print("list.pop(0) shifts every element (O(n) each, O(n^2) total);")
    print("dequeue just moves the head pointer (O(1) each, O(n) total).")
    print()


if __name__ == "__main__":
    linked_list_demo()
    stack_demo()
    queue_demo()
    timing_demo()
