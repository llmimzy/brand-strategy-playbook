import unittest
from tools.metrics import asset_scores, geo_scores, contribution

class MetricsTests(unittest.TestCase):
    def test_assets(self):
        result = asset_scores(100, 50, 70)
        self.assertEqual(result["fame"], 0.5)
        self.assertAlmostEqual(result["uniqueness"], 5/7)
    def test_empty_asset(self):
        self.assertIsNone(asset_scores(0, 0, 0)["fame"])
    def test_invalid_asset(self):
        with self.assertRaises(ValueError):
            asset_scores(100, 101, 101)
    def test_geo(self):
        r = geo_scores([dict(brand_mentioned=1, brand_cited=0, factual_claims=3, correct_claims=2),dict(brand_mentioned=0, brand_cited=0, factual_claims=0, correct_claims=0)])
        self.assertEqual(r["mention_rate"], .5)
        self.assertAlmostEqual(r["claim_accuracy"], 2/3)
    def test_empty_geo(self):
        self.assertIsNone(geo_scores([])["claim_accuracy"])
    def test_invalid_geo(self):
        with self.assertRaises(ValueError):
            geo_scores([dict(brand_mentioned=2, brand_cited=0, factual_claims=0, correct_claims=0)])
    def test_contribution(self):
        r = contribution(80, 100, 65, 2000)
        self.assertEqual(r["incremental_contribution"], 800)
        self.assertAlmostEqual(r["break_even_units"], 2000/35)
    def test_no_break_even(self):
        self.assertIsNone(contribution(10, 10, 10, 20)["break_even_units"])
