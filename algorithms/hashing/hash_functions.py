from __future__ import annotations

MASK_32 = 0xFFFFFFFF


# Adds the character codes. Ignores order, so anagrams like "cat" and "act"
# always collide. Included as an example of a poor hash.
def additive_hash(key: str) -> int:
    return sum(ord(ch) for ch in key)


# Treats the string as a number in base 31: h = h * base + char for each
# character, so position matters. Kept small with % mod.
def polynomial_hash(key: str, base: int = 31, mod: int = 1_000_000_009) -> int:
    h = 0
    for ch in key:
        h = (h * base + ord(ch)) % mod
    return h


# Dan Bernstein's hash: starts at 5381 and does h * 33 + char per character
# ((h << 5) + h is h * 33). Masked to 32 bits like a C unsigned int.
def djb2(key: str) -> int:
    h = 5381
    for ch in key:
        h = ((h << 5) + h + ord(ch)) & MASK_32
    return h


# FNV-1a: for each byte, XOR it into h then multiply by the FNV prime.
# Mixes bits well, so small key changes give very different hashes.
def fnv1a(key: str) -> int:
    h = 0x811C9DC5
    for byte in key.encode("utf-8"):
        h ^= byte
        h = (h * 0x01000193) & MASK_32
    return h
