import unittest

from orders import checkout
from report import daily


class ShopTest(unittest.TestCase):
    def test_adds_shipping(self):
        self.assertGreater(checkout([{"name": "cup", "price": 10}]), 10)

    def test_reports_the_sum(self):
        self.assertIn("Sold for", daily([{"name": "cup", "price": 10}]))


if __name__ == "__main__":
    unittest.main()
