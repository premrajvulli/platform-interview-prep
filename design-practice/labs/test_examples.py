import unittest

from labs.links import handle_get, resolve
from labs.expiry import is_active
from labs.seat import demo
from labs.bucket import Bucket


class Examples(unittest.TestCase):
    def test_redirect(self):
        url = "https://example.org/learn"
        self.assertEqual(handle_get("abc", {"abc": url}), (302, {"Location": url}))

    def test_absent(self):
        self.assertIsNone(resolve("missing", {}))
        self.assertEqual(handle_get("missing", {}), (404, {}))

    def test_boundary(self):
        self.assertEqual([is_active(t, 60) for t in (59, 60, 61)], [True, False, False])

    def test_no_expiry(self):
        self.assertTrue(is_active(1000))

    def test_old_version(self):
        self.assertEqual(demo(), (True, False, ("A", 8)))

    def test_burst(self):
        b = Bucket(3, 1)
        self.assertEqual([b.allow(t) for t in (0, 0, 0, 0, 2, 2)],
                         [True, True, True, False, True, True])

    def test_idle_cap(self):
        b = Bucket(1, 2)
        self.assertTrue(b.allow(100))
        self.assertFalse(b.allow(100))

    def test_bad_time(self):
        with self.assertRaises(ValueError):
            Bucket(1, 2, last=4).allow(3)


if __name__ == "__main__":
    unittest.main()
