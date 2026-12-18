import unittest
from calculator import add


class TestCalculator(unittest.TestCase):

    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_number(self):
        self.assertEqual(add(-2, 5), 3)

    def test_add_decimal_numbers(self):
        self.assertEqual(add(1.5, 2.25), 3.75)


if name == "__main__":
    unittest.main()
