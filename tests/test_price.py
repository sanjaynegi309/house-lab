import unittest

from backend.predictor import predict_price


class PriceTests(unittest.TestCase):
    def test_reference_house(self):
        self.assertEqual(predict_price(1000, 2), 5400000)

    def test_studio(self):
        self.assertEqual(predict_price(500, 0), 2500000)
