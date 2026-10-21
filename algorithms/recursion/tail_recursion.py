from __future__ import annotations

from typing import Any, Callable, Sequence, Union


# Tail-recursive factorial: the running product is carried in acc, so the
# recursive call is the last thing that happens. Python still grows the stack.
def factorial_tail(n: int, acc: int = 1) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    if n <= 1:
        return acc
    return factorial_tail(n - 1, acc * n)


# Tail-recursive Fibonacci: a and b hold two consecutive Fibonacci numbers
# and slide forward one step per call, taking O(n) time.
def fibonacci_tail(n: int, a: int = 0, b: int = 1) -> int:
    if n < 0:
        raise ValueError("fibonacci is undefined for negative numbers")
    if n == 0:
        return a
    return fibonacci_tail(n - 1, b, a + b)


# Tail-recursive list sum: i walks the list and acc holds the total so far.
def list_sum_tail(items: Sequence[int], i: int = 0, acc: int = 0) -> int:
    if i == len(items):
        return acc
    return list_sum_tail(items, i + 1, acc + items[i])


# factorial_tail rewritten as a while loop: the parameters become variables
# and the tail call becomes the next iteration. Uses constant stack space.
def factorial_loop(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    acc = 1
    while n > 1:
        n, acc = n - 1, acc * n
    return acc


Thunk = Callable[[], Any]


# Keeps calling result while it is a function (a thunk for the next step)
# and returns the first non-callable value. Runs deep recursion in a flat loop.
def trampoline(result: Union[Thunk, Any]) -> Any:
    while callable(result):
        result = result()
    return result


# One step of factorial for the trampoline: returns the answer when done,
# otherwise returns a lambda for the next step instead of calling it.
def _factorial_bounce(n: int, acc: int) -> Union[Thunk, int]:
    if n <= 1:
        return acc
    return lambda: _factorial_bounce(n - 1, acc * n)


# Factorial that works for any n without hitting the recursion limit,
# by running _factorial_bounce through trampoline.
def factorial_trampolined(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    return trampoline(_factorial_bounce(n, 1))
