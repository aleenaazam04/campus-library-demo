import unittest

from library.utils import calculate_fine, days_late, format_title


class UtilsTest(unittest.TestCase):
    def test_no_fine_when_on_time(self):
        self.assertEqual(calculate_fine(0), 0)

    def test_fine_is_capped(self):
        self.assertEqual(calculate_fine(1000), 500)

    def test_days_late(self):
        self.assertEqual(days_late(0, 3 * 86400), 3)

    def test_format_title(self):
        self.assertEqual(format_title("clean code"), "Clean Code")


if __name__ == "__main__":
    unittest.main()
