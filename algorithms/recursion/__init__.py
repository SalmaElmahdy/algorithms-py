"""Recursion and tail recursion."""

from algorithms.recursion.recursion import (
    factorial,
    fibonacci,
    fibonacci_memo,
    flatten,
    list_sum,
    power,
)
from algorithms.recursion.tail_recursion import (
    factorial_loop,
    factorial_tail,
    factorial_trampolined,
    fibonacci_tail,
    list_sum_tail,
    trampoline,
)

__all__ = [
    "factorial",
    "factorial_loop",
    "factorial_tail",
    "factorial_trampolined",
    "fibonacci",
    "fibonacci_memo",
    "fibonacci_tail",
    "flatten",
    "list_sum",
    "list_sum_tail",
    "power",
    "trampoline",
]
