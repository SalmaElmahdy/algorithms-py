# algorithms-py

A small, well-documented collection of classic algorithms in Python, written to
learn from. It covers:

- **Sorting**: merge sort, quick sort, bubble sort, selection sort
- **Recursion**: plain recursion, memoization, tail recursion, trampolines
- **Hashing**: hash functions and a hash map built from scratch
- **Data structures**: singly linked list, stack, queue

## Layout

```
algorithms-py/
├── algorithms/
│   ├── __init__.py
│   ├── sorting/
│   │   ├── merge_sort.py      # stable, O(n log n) guaranteed, uses extra memory
│   │   ├── quick_sort.py      # in-place, O(n log n) average, O(n^2) worst case
│   │   ├── bubble_sort.py     # stable, O(n^2), O(n) on sorted input (early exit)
│   │   └── selection_sort.py  # not stable, always O(n^2), at most n-1 swaps
│   ├── recursion/
│   │   ├── recursion.py       # factorial, fibonacci (+memo), power, flatten
│   │   └── tail_recursion.py  # accumulator versions, loop, trampoline
│   ├── hashing/
│   │   ├── hash_functions.py  # additive, polynomial, djb2, FNV-1a
│   │   └── hash_map.py        # separate chaining, resizes at load 0.75
│   └── data_structures/
│       ├── linked_list.py     # singly linked, head + tail pointers
│       ├── stack.py           # LIFO, built on LinkedList (top = head)
│       └── queue.py           # FIFO, built on LinkedList (enqueue at tail)
├── tests/                     # unittest suite (also runs under pytest)
├── demo.py                    # sorting comparison
├── demo_recursion.py          # call stacks, memoization, recursion limit
├── demo_hashing.py            # collisions, distribution, resizing
├── demo_data_structures.py    # brackets with a stack, list.pop(0) vs queue
└── README.md
```

## Usage

```python
from algorithms.sorting import bubble_sort, merge_sort, quick_sort, selection_sort
from algorithms.recursion import factorial, factorial_trampolined, fibonacci_memo
from algorithms.hashing import HashMap, fnv1a
from algorithms.data_structures import LinkedList, Queue, Stack

merge_sort([5, 2, 9, 1])              # -> [1, 2, 5, 9]
bubble_sort([5, 2, 9, 1])             # -> [1, 2, 5, 9]

factorial(5)                          # -> 120
fibonacci_memo(50)                    # -> 12586269025
factorial_trampolined(5000)           # works, no RecursionError

m = HashMap(hash_fn=fnv1a)
m["cat"] = 1
m["cat"]                              # -> 1
"dog" in m                            # -> False

s = Stack([1, 2, 3])
s.pop()                               # -> 3 (last in, first out)
q = Queue([1, 2, 3])
q.dequeue()                           # -> 1 (first in, first out)
LinkedList([1, 2, 3])                 # -> LinkedList([1 -> 2 -> 3])
```

The sorting functions take a single sequence and **return a new list**, never
mutating the input. They are deliberately minimal: unlike the built-in
`sorted()`, they take no `key` or `reverse` argument.

## Run the demos

```bash
python demo.py            # sorting: correctness, stability, timing
python demo_recursion.py  # traced call stacks, memoization, recursion limit
python demo_hashing.py    # hash values, collisions, bucket spread, resizing
python demo_data_structures.py  # linked list ops, stack, queue, timing
```

## Run the tests

No dependencies required — the suite uses the standard library:

```bash
python -m unittest discover tests
# or, if you have pytest:
python -m pytest
```

---

# Sorting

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

## Bubble sort

Walk through the list comparing **neighbours**. If a pair is in the wrong
order, swap it. After one full pass, the largest item has "bubbled up" to the
end. Repeat for the rest of the list.

```
[5, 2, 9, 1]
pass 1: [2, 5, 9, 1] → [2, 5, 9, 1] → [2, 5, 1, 9]   9 is now in place
pass 2: [2, 5, 1, 9] → [2, 1, 5, 9]                   5 is now in place
pass 3: [1, 2, 5, 9]                                  done
```

**Early exit:** if a whole pass makes **no swaps**, the list is already sorted,
so it stops. That makes bubble sort O(n) on sorted input.

- Time: **O(n²)** in general, **O(n)** on already-sorted input
- Stable: **yes**, because it only swaps neighbours, so equal items never jump
  over each other

## Selection sort

Find the **smallest** item in the unsorted part and swap it to the front.
Then do the same for the rest of the list.

```
[5, 2, 9, 1]
smallest is 1 → swap with 5 → [1, 2, 9, 5]
smallest of [2, 9, 5] is 2 → already there → [1, 2, 9, 5]
smallest of [9, 5] is 5 → swap with 9 → [1, 2, 5, 9]
```

- Time: **always O(n²)**, even on sorted input, because it scans the whole rest
  of the list every time to be sure it found the smallest
- Swaps: **at most n − 1**, useful when writing to memory is expensive
- Stable: **no**, because a long-distance swap can jump an item over another
  item with the same value (the demo shows `2a` and `2c` ending up reversed)

## What O(n²) looks like

From `demo.py` (milliseconds):

```
       n |     bubble |  selection |      merge |      quick
     250 |       2.25 |       1.18 |       0.37 |       0.20
     500 |       9.62 |       4.66 |       0.84 |       0.44
    1000 |      42.20 |      18.09 |       1.66 |       0.91
    2000 |     166.67 |      64.91 |       3.95 |       3.04
```

Every time n **doubles**, bubble and selection sort take about **4× as long**.
That is the signature of O(n²). Merge and quick sort only roughly double.

> For real applications, prefer Python's built-in `sorted()` / `list.sort()`.
> It uses **Timsort** (a stable, adaptive merge sort) and is implemented in C.
> These implementations are here to learn from.

---

# Recursion

## What recursion is

A **recursive** function is one that calls itself on a smaller version of the
same problem. Every recursive function needs two parts:

1. **Base case**: a small input where the answer is known directly, so the
   function stops calling itself.
2. **Recursive step**: break the problem into a smaller one, call yourself,
   and use the result.

```python
def factorial(n):
    if n <= 1:                    # base case
        return 1
    return n * factorial(n - 1)   # recursive step
```

Without a base case, the function would call itself forever.

## The call stack

Every time a function is called, Python adds a **frame** to the **call
stack**. A frame holds that call's variables and the spot to come back to. It
is removed only when that call returns.

For `factorial(4)`, the work happens on the way **back up**:

```
factorial(4)
  factorial(3)
    factorial(2)
      factorial(1)
      -> 1   (base case)
    -> 2 * factorial(1) = 2
  -> 3 * factorial(2) = 6
-> 4 * factorial(3) = 24
```

All four frames exist at the same time, each waiting to do its
multiplication.

## The functions in `recursion.py`

| Function | Idea | Cost |
|---|---|---|
| `factorial(n)` | `n * factorial(n - 1)` | O(n) time, O(n) stack |
| `list_sum(items)` | first item + sum of the rest | O(n) stack |
| `fibonacci(n)` | `fib(n-1) + fib(n-2)` | **exponential** time |
| `fibonacci_memo(n)` | same, but remembers answers | O(n) time |
| `power(base, exp)` | square the answer for `exp // 2` | O(log exp) |
| `flatten(nested)` | recurse into every inner list | visits each item once |

## Memoization

Plain `fibonacci` calls itself **twice**, and those calls repeat the same work:

```
fib(5)
├── fib(4)
│   ├── fib(3)        ← computed here
│   └── fib(2)
└── fib(3)            ← and again here
```

The number of calls roughly doubles with each step up in n, so the time grows
exponentially. `fibonacci_memo` stores each answer in a dictionary (`memo`) the
first time it is computed, and looks it up after that. Each value is computed
only once:

```
fibonacci       (n=27): ~39 ms
fibonacci_memo  (n=27): ~0.016 ms
```

## The recursion limit

Python allows about **1000** frames on the stack by default
(`sys.getrecursionlimit()`). Going deeper raises `RecursionError`. This is
called a **stack overflow**: the stack ran out of room.

---

# Tail recursion

## What a tail call is

A call is a **tail call** when it is the **very last thing** the function
does, with nothing left to calculate after it returns.

```python
return n * factorial(n - 1)           # NOT a tail call: still has to multiply
return factorial_tail(n - 1, acc * n) # tail call: just passes the answer up
```

To turn a function into tail-recursive form, add an **accumulator** (`acc`)
parameter that carries the answer-so-far down into the next call:

```python
def factorial_tail(n, acc=1):
    if n <= 1:
        return acc                      # the answer is already built
    return factorial_tail(n - 1, acc * n)
```

Now the work happens on the way **down**:

```
factorial_tail(4, acc=1)
  factorial_tail(3, acc=4)
    factorial_tail(2, acc=12)
      factorial_tail(1, acc=24)
      -> 24   (answer is already in acc)
```

## Tail-call elimination

Look at those frames: once `factorial_tail(4, 1)` calls
`factorial_tail(3, 4)`, the old frame has **nothing left to do**. It will only
pass the answer back up unchanged. Keeping it is pointless.

**Tail-call elimination** is a language feature where the compiler notices
this and **reuses the current frame** for the next call instead of adding a
new one. The stack stays at **one frame** no matter how big n is. Scheme,
Haskell, Scala (with `@tailrec`) and optimised C/C++ do this.

**Python deliberately does not.** Guido van Rossum rejected it because it would
remove frames from error tracebacks and make debugging harder. So in Python,
tail recursion builds up frames exactly like plain recursion:

| | `factorial` | `factorial_tail` |
|---|---|---|
| Work left after the recursive call? | Yes (`n * ...`) | No |
| Could a language drop the old frame? | No | Yes, if it supports tail-call elimination |
| Frames used in Python for input n | n | **still n** |

That is why `demo_recursion.py` shows `RecursionError` for **both** versions
at n = 1100.

## Getting constant stack space in Python

**Constant stack** (O(1) stack space) means the stack does not grow as n
grows. There are two ways to get it.

### 1. Rewrite as a loop

Any tail-recursive function converts mechanically into a loop: the parameters
become variables, and the tail call becomes "update the variables and go
around again".

```python
def factorial_loop(n):
    acc = 1
    while n > 1:
        n, acc = n - 1, acc * n    # same as calling factorial_tail(n - 1, acc * n)
    return acc
```

This is exactly what tail-call elimination would have done automatically. In
Python, **this is the approach to use in practice.**

### 2. A trampoline

Instead of **making** the next call, the function **returns a description of
it**: a small function with no arguments (a **thunk**) that will make the call
when run.

```python
def _factorial_bounce(n, acc):
    if n <= 1:
        return acc                                    # done: a real value
    return lambda: _factorial_bounce(n - 1, acc * n)  # "call me next", not called yet
```

Because the function returns immediately, its frame is removed. A plain loop
(the **trampoline**) then keeps running the thunks until it gets a real value:

```python
def trampoline(result):
    while callable(result):   # still a "next step"?
        result = result()     # run that one step
    return result             # a real value: finished
```

Step by step for `factorial_trampolined(4)`:

```
_factorial_bounce(4, 1)  -> returns thunk A        (stack depth back to 0)
loop runs A -> _factorial_bounce(3, 4)  -> returns thunk B
loop runs B -> _factorial_bounce(2, 12) -> returns thunk C
loop runs C -> _factorial_bounce(1, 24) -> returns 24
24 is not callable -> loop ends, returns 24
```

The stack never gets deeper than about two frames. Each step "bounces" back to
the loop, which is where the name comes from.

| Version | Stack depth for input n | n = 1100 |
|---|---|---|
| `factorial` | n | RecursionError |
| `factorial_tail` | n (Python doesn't optimise it) | RecursionError |
| `factorial_loop` | 1 | works |
| `factorial_trampolined` | about 2 | works |

A trampoline only works with **tail** calls. It is worth knowing because it
shows how languages without tail-call elimination can still run deep
recursion (for example in JavaScript, and in interpreters and parsers written
in continuation-passing style).

---

# Hashing

## The problem a hash map solves

Say you want to store values by name:

```
"cat" → 1
"dog" → 2
"act" → 3
```

In a plain list, finding `"act"` means checking items one by one: **O(n)**.
With a million items, that could mean a million checks.

A list **is** instant when you know the position: `data[5]` jumps straight
there. But our keys are words, not positions. A hash map turns a word into a
position so it can jump straight to it.

## Step 1: a hash function turns a key into a number

A **hash function** takes a key and returns a number. It must **always give
the same number for the same key**.

The simplest one, `additive_hash`, adds up the code of each letter
(`ord('a')` is 97):

```
"cat" →  c=99  + a=97  + t=116 = 312
"dog" →  d=100 + o=111 + g=103 = 314
"act" →  a=97  + c=99  + t=116 = 312
"bee" →  b=98  + e=101 + e=101 = 300
```

## Step 2: the number picks a bucket

The map has a fixed number of **buckets** (numbered boxes). 312 is too big to
be a box number, so we take the remainder after dividing by the number of
boxes:

```
312 % 4 = 0    (312 = 78×4 + 0)
314 % 4 = 2    (314 = 78×4 + 2)
```

The remainder is always between 0 and `boxes - 1`, so it is always a valid
box. In `hash_map.py`:

```python
def _index(self, key):
    return self._hash_fn(key) % len(self._buckets)
```

```
key → hash function → big number → % boxes → box number
```

## Step 3: adding items (`put`)

Start with 4 empty boxes, using `additive_hash`:

```
m["cat"] = 1    312 % 4 = 0        m["dog"] = 2    314 % 4 = 2

box 0: [("cat", 1)]                box 0: [("cat", 1)]
box 1: []                          box 1: []
box 2: []                          box 2: [("dog", 2)]
box 3: []                          box 3: []
```

## Step 4: collisions

`m["act"] = 3`: 312 % 4 = **0**, but box 0 already holds `"cat"`.

When two different keys land in the same box, that is a **collision**. This
map uses **separate chaining**: each box is a small **list**, and the new pair
is added to it.

```
box 0: [("cat", 1), ("act", 3)]   ← two keys share box 0
box 1: []
box 2: [("dog", 2)]
box 3: []
```

That is why the buckets are a **list of lists**:

```python
self._buckets = [[] for _ in range(capacity)]    # [[], [], [], []]
```

Collisions **cannot be avoided completely**: there are endless possible keys
but only a few boxes (the *pigeonhole principle*). A good hash function only
makes them rare.

## Step 5: finding items (`get`)

`m["act"]`:

1. `hash("act") % 4 = 0` → **go straight to box 0**. Boxes 1–3 are never looked at.
2. Box 0 holds `[("cat", 1), ("act", 3)]`. Compare each key: `"cat"` no,
   `"act"` yes → return **3**.

```python
def get(self, key, default=None):
    for k, v in self._buckets[self._index(key)]:   # jump to ONE box
        if k == key:                               # check the few items in it
            return v
    return default
```

This is fast because you only search **one small box**, not the whole map.
Step 2 is needed because, after a collision, one box can hold several keys.

`remove` works the same way: find the box, find the key in it, delete that
pair.

## Step 6: load factor and resizing

If the number of boxes never changed, the boxes would fill up and searching
would get slow again. The map watches the **load factor**:

```
load factor = number of items ÷ number of boxes
```

After `cat`, `dog`, `act`: 3 ÷ 4 = **0.75**, which is fine.

`m["bee"] = 4`: 4 ÷ 4 = **1.0**, above the 0.75 limit. So the map:

1. creates **8** new empty boxes (double the old 4), and
2. moves **every** item, working out each box number again with `% 8`:

```
cat: 312 % 8 = 0        box 0: [("cat", 1), ("act", 3)]
act: 312 % 8 = 0        box 1: []
dog: 314 % 8 = 2        box 2: [("dog", 2)]
bee: 300 % 8 = 4        box 3: []
                        box 4: [("bee", 4)]
                        box 5–7: []
```

**Why every item has to move:** the box number is `hash % number of boxes`.
When 4 becomes 8, the answer can change (`300 % 4 = 0` but `300 % 8 = 4`). If
items stayed where they were, lookups would check the wrong box.

Resizing costs O(n), but because the map **doubles** each time, it happens
less and less often (after 3 items, then 6, 12, 24, …). Averaged over all
inserts, each `put` is still **O(1)**. This is called **amortized O(1)**.

## Good and bad hash functions

A good hash function is:

| Property | Meaning | Why it matters |
|---|---|---|
| **Deterministic** | same key → same number, every time | otherwise you never find the key again |
| **Spreads keys evenly** | similar keys → very different numbers | fewer collisions |
| **Fast** | one pass over the key | it runs on every lookup |

`additive_hash` fails the second rule: adding ignores order, so
`"cat"` and `"act"` (and every other pair of anagrams) **always** collide.

The better functions in `hash_functions.py` make the **position of each
letter matter**:

| Function | Idea | Quality |
|---|---|---|
| `additive_hash` | add the letters | bad: order doesn't matter |
| `polynomial_hash` | `h = h × 31 + letter` | good |
| `djb2` | start at 5381, `h = h × 33 + letter` | good |
| `fnv1a` | `h = (h XOR byte) × big prime` | very good |

`polynomial_hash` step by step:

```
"cat":  h = 0
        h = 0    × 31 + 99  = 99
        h = 99   × 31 + 97  = 3166
        h = 3166 × 31 + 116 = 98262

"act":  h = 0
        h = 0    × 31 + 97  = 97
        h = 97   × 31 + 99  = 3106
        h = 3106 × 31 + 116 = 96402     ← different from "cat"
```

From `demo_hashing.py`, 1000 random keys in 101 buckets (ideal is about 10
per bucket):

```
           hash |  empty | longest chain
  additive_hash |      9 |            29
polynomial_hash |      0 |            18
           djb2 |      0 |            19
          fnv1a |      0 |            18
```

**The worst possible hash** always returns the same number. Every key lands
in one box and the map turns into one long list, so lookups slow down from
**O(1) to O(n)**. **A hash map is only as fast as its hash function.**

> These are **not** cryptographic hashes (like SHA-256). They are fast and
> spread keys well, but are easy to attack on purpose. Never use them for
> passwords.

## Why multiply by 31?

Multiplying makes the **position** of each letter matter. The number 31 was
chosen because it satisfies four requirements.

### 1. Multiply at all, so order matters

```
h = c × 31²  +  a × 31  +  t
    ↑ first     ↑ middle    ↑ last
    weight 961  weight 31   weight 1
```

This is like place values in ordinary numbers: in 312 the "3" is worth 300
and the "2" is worth 2. Swapping letters swaps their weights, so the result
changes. With a multiplier of 1 there are no weights, and `"cat"` = `"act"`.

### 2. At least as big as the alphabet, to avoid "carrying" collisions

If the multiplier is small, a change in one letter can be cancelled by a
change in the next. Tested on all 17,576 three-letter words (`aaa`–`zzz`):

| Multiplier | Collision example | Different hashes |
|---|---|---|
| 1 | `"cat"` = `"act"` | 76 |
| 2 | `"ae"` = `"bc"` (97×2+101 = 98×2+99 = 295) | 176 |
| 10 | `"ak"` = `"ba"` (97×10+107 = 98×10+97 = 1077) | 2,776 |
| 26 | none | 17,576 (every word unique) |
| 31 | none | 17,576 (every word unique) |

The letters a–z span 26 values. With a multiplier of at least 26, one step
in an earlier letter is bigger than any possible change in the later letters,
so they can't cancel out, the same way every 3-digit number is unique in
base 10.

### 3. Odd (and prime), so no letters get thrown away

Base 32 also gives every word a unique hash, but look at what happens with
**64 buckets** (`hash % 64`):

| Multiplier | Buckets used (out of 64) |
|---|---|
| 31 | 64 (all) |
| 32 | 52 (12 always empty) |

32 × 32 = 1024, which is divisible by 64, so:

```
hash % 64 = (first×1024 + second×32 + third) % 64
          = (           second×32 + third) % 64    ← first letter vanished
```

With an even multiplier, early letters are multiplied into multiples of 64
and disappear under `%`. Bucket counts are often powers of 2 (this `HashMap`
uses 8, 16, 32, …), so this really happens. An **odd** number shares no
factor with powers of 2, so every letter still counts. A **prime** shares no
factor with any table size, so it creates the fewest patterns.

### 4. Fast to compute

```
h × 31 = h × 32 − h = (h << 5) − h
```

`<< 5` shifts the bits left by 5 places, which multiplies by 32 and is very
cheap for a CPU. `djb2` uses 33 for the same reason: `(h << 5) + h`.

**Why 31 specifically:** it is the smallest number that is larger than 26,
odd, prime, next to a power of 2, and small enough that the numbers grow
slowly. Java's `String.hashCode()` has used 31 for decades, and it became a
standard choice. 37, 53 and 131 also work well: 31 isn't magic.

The `% 1_000_000_009` in `polynomial_hash` is a **large prime** for the same
reason: it keeps the number from growing forever without creating patterns.

## Rules for keys

1. **Equal keys must have equal hashes.** If `a == b` but
   `hash(a) != hash(b)`, they go to different boxes and `get` never finds the
   key. That is why a Python class that defines `__eq__` must also define
   `__hash__`.
2. **Keys must not change after insertion.** If a key changes, its hash
   changes, and it is stuck in the wrong box. That is why Python won't accept
   a `list` as a dict key but will accept a `tuple`.

## Python's `dict`

Python's built-in `dict` solves the same problem a different way, called
**open addressing**. There are no lists inside the boxes: on a collision, it
tries another slot in the same array, following a set sequence of slots.
This uses less memory and is faster for the CPU, but makes deleting trickier.
The main ideas are the same: hash → index → handle collisions → resize.

## Vocabulary

| Word | Meaning |
|---|---|
| **hash function** | turns a key into a number (same key → same number, every time) |
| **bucket** | one slot in the table; here, a small list of `(key, value)` pairs |
| **index** | which bucket a key goes in: `hash % number of buckets` |
| **collision** | two different keys land in the same bucket |
| **separate chaining** | handling collisions by keeping a list in each bucket |
| **load factor** | items ÷ buckets: how full the table is |
| **resize / rehash** | when too full, double the buckets and re-place every item |
| **amortized O(1)** | an occasional slow step, averaged over many fast ones |

---

# Data structures

## Linked list

A linked list stores each value in its own **node**, and each node points to the
next one. There is no contiguous block of memory, so there is nothing to shift
when you add or remove at the front: you just re-point a pointer.

```
head                         tail
 │                            │
 ▼                            ▼
[1|•]──▶[2|•]──▶[3|•]──▶[4|None]
```

`LinkedList` keeps pointers to both the **head** and the **tail**, plus a size
counter.

| Operation                     | Linked list | Python `list` |
| ----------------------------- | ----------- | ------------- |
| Add/remove at front           | **O(1)**    | O(n)          |
| Add at back (`append`)        | **O(1)**    | O(1) amortized |
| Remove at back (`pop_back`)   | O(n)        | **O(1)**      |
| Index `lst[i]`                | O(n)        | **O(1)**      |
| Search (`in`, `index`)        | O(n)        | O(n)          |
| `len()`                       | O(1)        | O(1)          |

`pop_back` is O(n) because this list is **singly** linked: to remove the tail
you need the node *before* it, and the only way to find it is to walk from the
head. A doubly linked list (each node also points back) makes it O(1), at the
cost of an extra pointer per node.

## Stack (LIFO)

**Last in, first out**, like a pile of plates. `push` puts a value on top, `pop`
takes the top one off, and `peek` looks at it. `Stack` uses the head of a
`LinkedList` as the top, so every operation is O(1).

Stacks show up whenever the most recent thing must be handled first: matching
brackets (see the demo), undo history, depth-first search, and the call stack
itself (see *The call stack* above).

## Queue (FIFO)

**First in, first out**, like a line at a shop. `enqueue` adds at the back,
`dequeue` removes from the front. `Queue` appends at the linked list's tail and
removes from its head, so both are O(1).

A plain Python `list` makes a poor queue: `list.pop(0)` shifts every remaining
element left, so it is O(n) and draining a queue of n items costs O(n²).
`demo_data_structures.py` times the difference. In real code, use
`collections.deque`, which is O(1) at both ends.

Queues show up whenever work must be handled in arrival order: task schedulers,
print queues, and breadth-first search.
