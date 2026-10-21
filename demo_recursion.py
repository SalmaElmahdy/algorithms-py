"""Runnable demo: recursion and tail recursion.

Run with:
    python demo_recursion.py
"""

from __future__ import annotations

import sys
import time

from algorithms.recursion import (
    factorial,
    factorial_loop,
    factorial_tail,
    factorial_trampolined,
    fibonacci,
    fibonacci_memo,
    fibonacci_tail,
    flatten,
    list_sum,
    power,
)


def trace_factorial(n: int, depth: int = 0) -> int:
    indent = "  " * depth
    print(f"{indent}factorial({n})")
    if n <= 1:
        print(f"{indent}-> 1   (base case)")
        return 1
    result = n * trace_factorial(n - 1, depth + 1)
    print(f"{indent}-> {n} * factorial({n - 1}) = {result}")
    return result


def trace_factorial_tail(n: int, acc: int = 1, depth: int = 0) -> int:
    indent = "  " * depth
    print(f"{indent}factorial_tail({n}, acc={acc})")
    if n <= 1:
        print(f"{indent}-> {acc}   (answer is already in acc)")
        return acc
    return trace_factorial_tail(n - 1, acc * n, depth + 1)


def call_stack_demo() -> None:
    print("== Plain recursion: work happens on the way BACK UP ==")
    trace_factorial(4)
    print()
    print("== Tail recursion: work happens on the way DOWN ==")
    trace_factorial_tail(4)
    print()


def basics_demo() -> None:
    print("== Recursive functions ==")
    print(f"factorial(10)            = {factorial(10)}")
    print(f"list_sum([3, 1, 4, 1, 5]) = {list_sum([3, 1, 4, 1, 5])}")
    print(f"power(2, 30)             = {power(2, 30)}")
    print(f"flatten([1,[2,[3,[4]]]]) = {flatten([1, [2, [3, [4]]]])}")
    print()


def fibonacci_demo() -> None:
    print("== Fibonacci: naive vs. memoized vs. tail-recursive (n=27) ==")
    for fn in (fibonacci, fibonacci_memo, fibonacci_tail):
        start = time.perf_counter()
        value = fn(27)
        ms = (time.perf_counter() - start) * 1000
        print(f"{fn.__name__:<16} = {value}   {ms:9.3f} ms")
    print("Naive recomputes the same subproblems exponentially many times.")
    print()


def depth_limit_demo() -> None:
    n = sys.getrecursionlimit() + 100
    print(f"== Deep input: n={n} (recursion limit is {sys.getrecursionlimit()}) ==")
    for fn in (factorial, factorial_tail):
        try:
            fn(n)
            print(f"{fn.__name__:<22}: ok")
        except RecursionError:
            print(f"{fn.__name__:<22}: RecursionError")
    for fn in (factorial_loop, factorial_trampolined):
        digits = len(str(fn(n)))
        print(f"{fn.__name__:<22}: ok ({digits} digits)")
    print()
    print("Python does not do tail-call elimination, so even the tail-recursive")
    print("version overflows. A loop or a trampoline is how you get constant stack.")


def main() -> None:
    call_stack_demo()
    basics_demo()
    fibonacci_demo()
    depth_limit_demo()


if __name__ == "__main__":
    main()
