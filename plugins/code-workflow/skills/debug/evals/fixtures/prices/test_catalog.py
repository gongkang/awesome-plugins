import unittest
from catalog import Catalog


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog({("east", "tea"): 1200, ("west", "tea"): 900,
                                ("east", "card"): 0})

    def test_quote(self):
        self.assertEqual(self.catalog.quote("west", [("tea", 2)]), 1800)

    def test_unknown(self):
        with self.assertRaises(ValueError):
            self.catalog.quote("west", [("card", 1)])
