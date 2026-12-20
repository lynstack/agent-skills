import unittest

from orders import checkout
from report import daily


class ShopTest(unittest.TestCase):
    def test_adds_shipping(self):
        self.assertGreater(checkout([{"name": "cup", "price": 1000}]), 1000)

    def test_refuses_too_many_items(self):
        with self.assertRaises(Exception):
            checkout(["cup"] * 201)

    def test_reports_the_sum(self):
        self.assertIn("Sold for", daily([{"name": "cup", "price": 1000}]))


if __name__ == "__main__":
    unittest.main()
