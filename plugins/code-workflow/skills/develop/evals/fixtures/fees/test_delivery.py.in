import unittest

from delivery import delivery_fee


class DeliveryTests(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(delivery_fee(), 500)

    def test_custom(self):
        self.assertEqual(delivery_fee(120), 120)
