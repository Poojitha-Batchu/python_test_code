"""Functional tests for the developer calculator sample."""

import unittest

from calculator import calculateTotal, format_amount


class CalculatorTests(unittest.TestCase):
    """Verify the expected calculator outputs used by the review runner."""

    def test_calculate_total(self):
        """Confirm that price and tax are added to produce the total."""
        self.assertEqual(calculateTotal(100, 20), 120)

    def test_format_amount(self):
        """Confirm that an amount is rendered with two decimal places."""
        self.assertEqual(format_amount(12), "12.00")


if __name__ == "__main__":
    unittest.main()
