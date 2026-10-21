from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence


# Returns n! = n * (n-1) * ... * 1. Base case: 0! and 1! are 1.
# The multiplication waits until the recursive call returns, so the stack grows with n.
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Returns the nth Fibonacci number (0, 1, 1, 2, 3, 5, ...) by calling itself twice.
# Recomputes the same values over and over, so it takes exponential time.
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("fibonacci is undefined for negative numbers")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Same result as fibonacci, but stores each computed value in memo
# so every n is calculated only once: O(n) time instead of exponential.
def fibonacci_memo(n: int, memo: Optional[Dict[int, int]] = None) -> int:
    if n < 0:
        raise ValueError("fibonacci is undefined for negative numbers")
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


# Sums a list as: first item + sum of the rest. Base case: an empty list sums to 0.
def list_sum(items: Sequence[int]) -> int:
    if not items:
        return 0
    return items[0] + list_sum(items[1:])


# Computes base ** exp by squaring the result for exp // 2, halving the problem
# each call: O(log exp) multiplications instead of exp.
def power(base: int, exp: int) -> int:
    if exp < 0:
        raise ValueError("negative exponents are not supported")
    if exp == 0:
        return 1
    half = power(base, exp // 2)
    if exp % 2 == 0:
        return half * half
    return half * half * base


# Turns arbitrarily nested lists/tuples into one flat list by recursing into
# every item that is itself a list or tuple.
def flatten(nested: Sequence[Any]) -> List[Any]:
    result: List[Any] = []
    for item in nested:
        if isinstance(item, (list, tuple)):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
