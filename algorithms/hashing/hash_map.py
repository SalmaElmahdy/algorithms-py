from __future__ import annotations

from typing import Any, Callable, Generic, Iterator, List, Optional, Tuple, TypeVar

K = TypeVar("K")
V = TypeVar("V")

_MISSING: Any = object()


# A key -> value map using separate chaining: each bucket is a list of
# (key, value) pairs, and it doubles its buckets when the load factor passes max_load.
class HashMap(Generic[K, V]):
    # Creates capacity empty buckets. hash_fn turns a key into an int (default: built-in hash).
    def __init__(
        self,
        capacity: int = 8,
        hash_fn: Callable[[K], int] = hash,
        max_load: float = 0.75,
    ) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._hash_fn = hash_fn
        self._max_load = max_load
        self._buckets: List[List[Tuple[K, V]]] = [[] for _ in range(capacity)]
        self._size = 0

    # Maps a key to its bucket number by wrapping its hash into 0 .. capacity-1.
    def _index(self, key: K) -> int:
        return self._hash_fn(key) % len(self._buckets)

    # Inserts or updates key. Replaces the value if the key is already in its bucket,
    # otherwise appends it, then grows the table if it has become too full.
    def put(self, key: K, value: V) -> None:
        bucket = self._buckets[self._index(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self.load_factor > self._max_load:
            self._resize(len(self._buckets) * 2)

    # Returns the value for key by scanning only its bucket, or default if missing.
    def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
        for k, v in self._buckets[self._index(key)]:
            if k == key:
                return v
        return default

    # Deletes key from its bucket and returns its value. Raises KeyError if missing.
    def remove(self, key: K) -> V:
        bucket = self._buckets[self._index(key)]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return v
        raise KeyError(key)

    # Replaces the buckets with new_capacity empty ones and re-inserts every pair,
    # because each key's bucket depends on the capacity.
    def _resize(self, new_capacity: int) -> None:
        old = self._buckets
        self._buckets = [[] for _ in range(new_capacity)]
        for bucket in old:
            for key, value in bucket:
                self._buckets[self._index(key)].append((key, value))

    # Number of buckets.
    @property
    def capacity(self) -> int:
        return len(self._buckets)

    # Average items per bucket: size / capacity.
    @property
    def load_factor(self) -> float:
        return self._size / len(self._buckets)

    # How many pairs sit in each bucket, useful for seeing how evenly keys spread.
    def bucket_lengths(self) -> List[int]:
        return [len(bucket) for bucket in self._buckets]

    # Yields every (key, value) pair, bucket by bucket (not in insertion order).
    def items(self) -> Iterator[Tuple[K, V]]:
        for bucket in self._buckets:
            yield from bucket

    # Enables m[key] = value.
    def __setitem__(self, key: K, value: V) -> None:
        self.put(key, value)

    # Enables m[key]. Raises KeyError if missing; _MISSING tells a stored None apart from absence.
    def __getitem__(self, key: K) -> V:
        value = self.get(key, _MISSING)
        if value is _MISSING:
            raise KeyError(key)
        return value

    # Enables del m[key].
    def __delitem__(self, key: K) -> None:
        self.remove(key)

    # Enables key in m.
    def __contains__(self, key: object) -> bool:
        return self.get(key, _MISSING) is not _MISSING

    # Enables len(m): the number of stored keys.
    def __len__(self) -> int:
        return self._size

    # Enables for key in m: yields each key.
    def __iter__(self) -> Iterator[K]:
        for key, _ in self.items():
            yield key

    # Shows the map like a dict, e.g. HashMap({'a': 1}).
    def __repr__(self) -> str:
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in self.items())
        return f"HashMap({{{pairs}}})"
