"""Runnable demo: hash functions and a hash map.

Run with:
    python demo_hashing.py
"""

from __future__ import annotations

import random
import string
from typing import Callable, List

from algorithms.hashing import HashMap, additive_hash, djb2, fnv1a, polynomial_hash

HASH_FUNCTIONS: List[Callable[[str], int]] = [additive_hash, polynomial_hash, djb2, fnv1a]


def hash_values_demo() -> None:
    print("== Hash values ==")
    words = ["cat", "act", "listen", "silent"]
    print(f"{'key':>8} | " + " | ".join(f"{fn.__name__:>15}" for fn in HASH_FUNCTIONS))
    print("-" * 78)
    for word in words:
        print(f"{word:>8} | " + " | ".join(f"{fn(word):>15}" for fn in HASH_FUNCTIONS))
    print("additive_hash ignores order, so anagrams always collide.")
    print()


def distribution_demo() -> None:
    print("== Bucket distribution: 1000 keys into 101 buckets ==")
    rng = random.Random(1)
    keys = ["".join(rng.choices(string.ascii_lowercase, k=6)) for _ in range(1000)]
    print(f"{'hash':>15} | {'empty':>6} | {'longest chain':>13}")
    print("-" * 42)
    for fn in HASH_FUNCTIONS:
        buckets = [0] * 101
        for key in keys:
            buckets[fn(key) % 101] += 1
        print(f"{fn.__name__:>15} | {buckets.count(0):>6} | {max(buckets):>13}")
    print("Ideal is ~10 keys per bucket. Long chains mean slow lookups.")
    print()


def hash_map_demo() -> None:
    print("== HashMap in action ==")
    m: HashMap[str, int] = HashMap(capacity=4, hash_fn=fnv1a)
    for word in ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]:
        m[word] = len(word)
        print(f"put {word!r:<13} size={len(m)} capacity={m.capacity:<3} "
              f"load={m.load_factor:.2f} buckets={m.bucket_lengths()}")
    print()
    print(f"m['cherry']      = {m['cherry']}")
    print(f"'kiwi' in m      = {'kiwi' in m}")
    print(f"m.get('kiwi', 0) = {m.get('kiwi', 0)}")
    del m["apple"]
    print(f"after del apple  = {m}")
    print()


def worst_case_demo() -> None:
    print("== Worst case: a hash function that always returns 0 ==")
    m: HashMap[str, int] = HashMap(hash_fn=lambda key: 0)
    for i in range(20):
        m[f"key{i}"] = i
    print(f"bucket lengths: {m.bucket_lengths()}")
    print("Every key lands in one chain, so lookups degrade from O(1) to O(n).")


def main() -> None:
    hash_values_demo()
    distribution_demo()
    hash_map_demo()
    worst_case_demo()


if __name__ == "__main__":
    main()
