import unittest

from orchard import window_start


class WindowTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([window_start(n) for n in (0, 12, 13, 26)], [0, 0, 13, 26])

    def test_negative_minute(self):
        with self.assertRaises(ValueError):
            window_start(-1)
