import random
import unittest

from algorithms.hashing import HashMap, additive_hash, djb2, fnv1a, polynomial_hash

HASH_FUNCTIONS = [additive_hash, polynomial_hash, djb2, fnv1a]


class TestHashFunctions(unittest.TestCase):
    def test_deterministic(self):
        for fn in HASH_FUNCTIONS:
            self.assertEqual(fn("hello"), fn("hello"))

    def test_known_values(self):
        self.assertEqual(additive_hash("abc"), 97 + 98 + 99)
        self.assertEqual(djb2(""), 5381)
        self.assertEqual(fnv1a(""), 0x811C9DC5)
        self.assertEqual(fnv1a("a"), 0xE40C292C)

    def test_additive_hash_collides_on_anagrams(self):
        self.assertEqual(additive_hash("listen"), additive_hash("silent"))

    def test_better_hashes_separate_anagrams(self):
        for fn in [polynomial_hash, djb2, fnv1a]:
            self.assertNotEqual(fn("listen"), fn("silent"))

    def test_32_bit_hashes_stay_in_range(self):
        key = "x" * 1000
        for fn in [djb2, fnv1a]:
            self.assertTrue(0 <= fn(key) < 2 ** 32)


class TestHashMap(unittest.TestCase):
    def test_put_and_get(self):
        m = HashMap()
        m["a"] = 1
        m.put("b", 2)
        self.assertEqual(m["a"], 1)
        self.assertEqual(m.get("b"), 2)
        self.assertEqual(len(m), 2)

    def test_overwrite_keeps_size(self):
        m = HashMap()
        m["a"] = 1
        m["a"] = 99
        self.assertEqual(m["a"], 99)
        self.assertEqual(len(m), 1)

    def test_missing_key(self):
        m = HashMap()
        self.assertIsNone(m.get("nope"))
        self.assertEqual(m.get("nope", 0), 0)
        self.assertNotIn("nope", m)
        with self.assertRaises(KeyError):
            m["nope"]
        with self.assertRaises(KeyError):
            del m["nope"]

    def test_none_is_a_valid_value(self):
        m = HashMap()
        m["k"] = None
        self.assertIn("k", m)
        self.assertIsNone(m["k"])

    def test_delete(self):
        m = HashMap()
        m["a"] = 1
        m["b"] = 2
        del m["a"]
        self.assertNotIn("a", m)
        self.assertEqual(m.remove("b"), 2)
        self.assertEqual(len(m), 0)

    def test_resizes_under_load(self):
        m = HashMap(capacity=4)
        for i in range(100):
            m[i] = i * i
        self.assertGreater(m.capacity, 4)
        self.assertLessEqual(m.load_factor, 0.75)
        self.assertEqual([m[i] for i in range(100)], [i * i for i in range(100)])

    def test_everything_collides_still_works(self):
        m = HashMap(hash_fn=lambda key: 0)
        for word in ["pear", "fig", "apple"]:
            m[word] = len(word)
        self.assertEqual(m["apple"], 5)
        self.assertEqual(max(m.bucket_lengths()), 3)

    def test_custom_hash_functions(self):
        for fn in HASH_FUNCTIONS:
            m = HashMap(hash_fn=fn)
            for word in ["listen", "silent", "enlist"]:
                m[word] = word.upper()
            self.assertEqual(m["silent"], "SILENT")
            self.assertEqual(len(m), 3)

    def test_iteration(self):
        m = HashMap()
        for k, v in [("a", 1), ("b", 2), ("c", 3)]:
            m[k] = v
        self.assertEqual(sorted(m), ["a", "b", "c"])
        self.assertEqual(sorted(m.items()), [("a", 1), ("b", 2), ("c", 3)])

    def test_randomized_matches_dict(self):
        rng = random.Random(0)
        m = HashMap(hash_fn=fnv1a)
        expected = {}
        for _ in range(2000):
            key = str(rng.randint(0, 300))
            if rng.random() < 0.3 and key in expected:
                del m[key]
                del expected[key]
            else:
                value = rng.randint(0, 1000)
                m[key] = value
                expected[key] = value
        self.assertEqual(len(m), len(expected))
        self.assertEqual(dict(m.items()), expected)


if __name__ == "__main__":
    unittest.main()
