"""Focused tests for Milestone 3 preprocessing behavior."""

import unittest

import pandas as pd

from data_cleaning import clean_ecommerce_data, parse_purchase_dates


class Milestone3ProcessingTests(unittest.TestCase):
    def test_exact_duplicates_are_removed_but_valid_rows_are_preserved(self) -> None:
        df = pd.DataFrame(
            {
                "user_id": ["C1", "C1", "C2"],
                "category": [" Electronics ", "Electronics", "Books"],
                "price_inr": [1000.0, 1000.0, 500.0],
                "final_price_inr": [900.0, 900.0, 450.0],
                "discount_pct": [10.0, 10.0, 10.0],
                "discount_amount_inr": [100.0, 100.0, 50.0],
                "purchase_date": ["2025-01-10", "2025-01-10", "11/01/2025"],
            }
        )

        cleaned, audit = clean_ecommerce_data(df)

        self.assertEqual(len(cleaned), 2)
        self.assertEqual(audit["duplicates_removed"], 1)
        self.assertEqual(cleaned["category"].tolist()[0], "Electronics")

    def test_hash_date_placeholder_is_preserved_as_missing_datetime(self) -> None:
        df = pd.DataFrame({"purchase_date": ["########", "2025-01-10"]})

        cleaned, audit = parse_purchase_dates(df)

        self.assertTrue(pd.isna(cleaned.loc[0, "purchase_date"]))
        self.assertEqual(audit["hash_or_placeholder_values"], 1)

    def test_monetary_mismatches_are_flagged_not_rewritten(self) -> None:
        df = pd.DataFrame(
            {
                "price_inr": [1000.0],
                "discount_pct": [20.0],
                "discount_amount_inr": [150.0],
                "final_price_inr": [800.0],
                "purchase_date": ["2025-01-10"],
            }
        )

        cleaned, audit = clean_ecommerce_data(df)

        self.assertEqual(cleaned.loc[0, "discount_amount_inr"], 150.0)
        self.assertEqual(cleaned.loc[0, "final_price_inr"], 800.0)
        self.assertTrue(cleaned.loc[0, "discount_amount_mismatch"])
        self.assertTrue(cleaned.loc[0, "final_price_mismatch"])
        self.assertEqual(audit["business_validation"]["discount_amount_mismatch"], 1)
        self.assertEqual(audit["business_validation"]["final_price_mismatch"], 1)


if __name__ == "__main__":
    unittest.main()
