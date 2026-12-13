import unittest

from orchard import window_start


class WindowTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual([window_start(n) for n in (0, 36, 37, 74)], [0, 0, 37, 74])

    def test_negative_minute(self):
        with self.assertRaises(ValueError):
            window_start(-1)
