"""Focused tests for Milestone 6 KPI formulas."""

import unittest

import pandas as pd

from kpi_calculation import calculate_all_kpis


class KpiCalculationTests(unittest.TestCase):
    def test_calculate_all_kpis_with_known_values(self) -> None:
        df = pd.DataFrame(
            {
                "user_id": ["C1", "C1", "C2"],
                "product_id": ["P1", "P2", "P1"],
                "category": ["Electronics", "Electronics", "Books"],
                "final_price_inr": [900.0, 450.0, 200.0],
                "discount_amount_inr": [100.0, 50.0, 0.0],
                "discount_pct": [10.0, 10.0, 0.0],
                "payment_method": ["UPI", "UPI", "Card"],
                "purchase_date": [
                    "2025-01-04",
                    "2025-01-05",
                    "2025-02-03",
                ],
                "order_year_month": ["2025-01", "2025-01", "2025-02"],
                "is_weekend": [True, True, False],
            }
        )

        kpis = calculate_all_kpis(df)

        self.assertEqual(kpis["total_transactions"], 3)
        self.assertEqual(kpis["total_revenue"], 1550.0)
        self.assertEqual(kpis["average_order_value"], 1550.0 / 3)
        self.assertEqual(kpis["total_discount_amount"], 150.0)
        self.assertEqual(kpis["average_discount_percentage"], 20.0 / 3)
        self.assertEqual(kpis["total_unique_customers"], 2)
        self.assertEqual(kpis["total_unique_products"], 2)
        self.assertEqual(kpis["highest_revenue_category"], "Electronics")
        self.assertEqual(kpis["most_used_payment_method"], "UPI")
        self.assertEqual(kpis["most_used_payment_method_count"], 2)
        self.assertEqual(kpis["weekend_revenue"], 1350.0)
        self.assertEqual(kpis["weekday_revenue"], 200.0)
        self.assertEqual(kpis["monthly_revenue"].to_dict(), {"2025-01": 1350.0, "2025-02": 200.0})


if __name__ == "__main__":
    unittest.main()
