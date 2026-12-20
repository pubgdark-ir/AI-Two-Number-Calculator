"""آزمون‌های خودکار هسته محاسباتی."""
import unittest
from calculator import add, subtract, multiply, divide, calculate


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(12, 8), 20)

    def test_subtract(self):
        self.assertEqual(subtract(12, 8), 4)

    def test_multiply(self):
        self.assertEqual(multiply(12, 8), 96)

    def test_divide(self):
        self.assertEqual(divide(12, 4), 3)

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(12, 0)

    def test_dispatch_all_operations(self):
        self.assertEqual(calculate(9, 3, "add"), 12)
        self.assertEqual(calculate(9, 3, "subtract"), 6)
        self.assertEqual(calculate(9, 3, "multiply"), 27)
        self.assertEqual(calculate(9, 3, "divide"), 3)

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate(5, 3, "power")

    def test_non_string_operation(self):
        with self.assertRaises(ValueError):
            calculate(5, 3, None)

    def test_reject_boolean(self):
        with self.assertRaises(TypeError):
            add(True, 2)

    def test_reject_text(self):
        with self.assertRaises(TypeError):
            add("5", 2)

    def test_reject_infinity(self):
        with self.assertRaises(ValueError):
            add(float("inf"), 2)


if __name__ == "__main__":
    unittest.main()
