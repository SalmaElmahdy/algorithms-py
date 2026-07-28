# algorithms-py

A small, well-documented collection of classic algorithms in Python.
The first module covers two divide-and-conquer sorts — **merge sort** and
**quick sort** — and explains how they differ.

## Layout

```
algorithms-py/
├── algorithms/
│   ├── __init__.py
│   └── sorting/
│       ├── __init__.py
│       ├── merge_sort.py     # stable, O(n log n) guaranteed, uses extra memory
│       └── quick_sort.py     # in-place, O(n log n) average, O(n^2) worst case
├── tests/
│   └── test_sorting.py       # unittest suite (also runs under pytest)
├── demo.py                   # runnable comparison of the two sorts
└── README.md
```

## Usage

```python
from algorithms.sorting import merge_sort, quick_sort

merge_sort([5, 2, 9, 1])              # -> [1, 2, 5, 9]
quick_sort([5, 2, 9, 1])              # -> [1, 2, 5, 9]
```

Both functions take a single sequence and **return a new list**, never mutating
the input. They are deliberately minimal — unlike the built-in `sorted()`
## Run the demo

```bash
python demo.py
```

It shows correctness, stability differences, and a timing comparison.

## Run the tests

No dependencies required — the suite uses the standard library:

```bash
python -m unittest discover tests
# or, if you have pytest:
python -m pytest
```

## Merge sort vs. quick sort

Both are **divide-and-conquer** algorithms with **O(n log n)** average time,
but they make opposite trade-offs.

| Aspect            | Merge sort                          | Quick sort                                   |
| ----------------- | ----------------------------------- | -------------------------------------------- |
| Strategy          | Split evenly, then **merge**        | **Partition** around a pivot, then recurse   |
| Where the work is | In combining (the merge step)       | In dividing (the partition step)             |
| Best time         | O(n log n)                          | O(n log n)                                   |
| Average time      | O(n log n)                          | O(n log n)                                   |
| Worst time        | **O(n log n)** (guaranteed)         | **O(n²)** (hit by sorted input here)         |
| Extra space       | **O(n)** (needs a merge buffer)     | **O(log n)** (recursion stack, sorts in place) |
| Stable?           | **Yes** (equal items keep order)    | **No** (equal items may be reordered)        |
| Cache behavior    | Sequential, but non-local merges    | Very cache-friendly (in-place swaps)         |
| Parallelizes      | Easily (independent halves)         | Harder (partition is sequential)             |

### How to choose

- **Quick sort** is usually faster in practice and uses little extra memory —
  the default choice for in-memory arrays when stability isn't required. Its
  weakness is the O(n²) worst case. Real implementations make that rare with
  careful pivot selection (*median-of-three*, or a random pivot); this one keeps
  things simple and just takes the last element, so **already-sorted input hits
  the worst case** and exceeds Python's recursion limit past ~1000 elements.
- **Merge sort** gives a **guaranteed** O(n log n) and is **stable**, making it
  the right pick when you need predictable worst-case performance, stability
  (e.g. sorting records by one field without disturbing another), or when data
  doesn't fit in memory (external / on-disk sorting) or lives in a linked list.

> For real applications, prefer Python's built-in `sorted()` / `list.sort()`.
> It uses **Timsort** (a stable, adaptive merge sort) and is implemented in C.
> These implementations are here to learn from.
