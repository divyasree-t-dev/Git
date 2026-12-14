
import unittest

from payments.payment import Payment
from payments.refund_validator import validate_refund


class TestRefundValidation(unittest.TestCase):

    def setUp(self):
        self.payment = Payment("PAY101", 1000)

    def test_valid_refund(self):
        self.assertTrue(validate_refund(self.payment, 500))

    def test_zero_refund(self):
        with self.assertRaises(ValueError):
            validate_refund(self.payment, 0)

    def test_excess_refund(self):
        with self.assertRaises(ValueError):
            validate_refund(self.payment, 1500)

    def test_failed_payment(self):
        payment = Payment("PAY102", 1000, "FAILED")

        with self.assertRaises(ValueError):
            validate_refund(payment, 500)

    
    def test_string_refund(self):
        with self.assertRaises(ValueError):
            validate_refund(self.payment, "500")

    def test_boolean_refund(self):
        with self.assertRaises(ValueError):
            validate_refund(self.payment, True)

    def test_missing_payment(self):
        with self.assertRaises(ValueError):
            validate_refund(None, 500)

    def test_negative_refund(self):
        with self.assertRaises(ValueError):
            validate_refund(self.payment, -100)
            
if __name__ == "__main__":
    unittest.main()
