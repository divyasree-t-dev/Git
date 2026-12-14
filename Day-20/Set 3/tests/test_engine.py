import unittest
from pricing.engine import PriceRule, calculate_price

class PricingEngineTests(unittest.TestCase):
    def test_no_rule_returns_original_price(self):
        self.assertEqual(calculate_price(100), 100.0)

    def test_active_discount_is_applied(self):
        self.assertEqual(calculate_price(200, PriceRule("Festive", 20)), 160.0)

    def test_inactive_rule_is_ignored(self):
        self.assertEqual(calculate_price(200, PriceRule("Festive", 20, False)), 200.0)

    def test_zero_discount(self):
        self.assertEqual(calculate_price(99.99, PriceRule("No discount", 0)), 99.99)

    def test_full_discount(self):
        self.assertEqual(calculate_price(50, PriceRule("Clearance", 100)), 0.0)

    def test_discount_over_100_is_rejected(self):
        with self.assertRaises(ValueError):
            PriceRule("Invalid", 101)

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_price(-1)

    def test_boolean_price_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_price(True)

if __name__ == "__main__":
    unittest.main()
