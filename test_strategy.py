"""Unit tests for Marketplace Bidding Engine (optimizer.py)
"""

import csv
import unittest
from optimizer import estimate_cost, get_listing_cost


class TestCostEstimation(unittest.TestCase):

    def test_cost_formula_components(self):
        # 100 miles, 1 pet, not urgent: 35 + 55 + 45 = 135.00
        self.assertEqual(estimate_cost(100, 1, 0), 135.00)

        # 500 miles, 2 pets, urgent: 35 + 275 + 90 + 60 = 460.00
        self.assertEqual(estimate_cost(500, 2, 1), 460.00)

        # Zero miles check: 35 + 45 = 80.00
        self.assertEqual(estimate_cost(0, 1, 0), 80.00)

    def test_historical_won_jobs_fit(self):
        with open("history.csv", "r", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        won_jobs = [r for r in rows if r["outcome"] == "won"]
        self.assertEqual(len(won_jobs), 90)

        exact_matches = 0
        for r in won_jobs:
            pred = estimate_cost(r["miles"], r["pets"], r["urgent"])
            actual = float(r["our_cost"])
            if abs(pred - actual) < 0.01:
                exact_matches += 1

        # Exactly 89 of 90 won jobs match to the exact cent (1 single incident outlier)
        self.assertEqual(exact_matches, 89)

    def test_get_listing_cost_helper(self):
        sample = {"miles": "200", "pets": "1", "urgent": "0"}
        # 35 + 110 + 45 = 190.00
        self.assertEqual(get_listing_cost(sample), 190.00)


if __name__ == "__main__":
    unittest.main()
