"""Focused tests for Milestone 4 aggregations and dashboard payload."""

import unittest
import json
import tempfile
from pathlib import Path

import pandas as pd

from dashboard_data import build_dashboard_payload, export_dashboard_data
from kpi_calculation import calculate_all_kpis


class Milestone4AnalysisTests(unittest.TestCase):
    def setUp(self) -> None:
        self.df = pd.DataFrame(
            {
                "user_id": ["C1", "C1", "C2", "C3"],
                "category": ["Electronics", "Electronics", "Books", "Books"],
                "final_price_inr": [900.0, 450.0, 200.0, 800.0],
                "discount_amount_inr": [100.0, 50.0, 0.0, 200.0],
                "discount_pct": [10.0, 10.0, 0.0, 20.0],
                "payment_method": ["UPI", "UPI", "Card", "Card"],
                "purchase_date": [
                    "2025-01-04",
                    "2025-01-05",
                    "2025-02-03",
                    "2025-04-06",
                ],
                "order_year": [2025, 2025, 2025, 2025],
                "order_quarter": ["Q1", "Q1", "Q1", "Q2"],
                "order_weekday": ["Saturday", "Sunday", "Monday", "Sunday"],
                "order_year_month": ["2025-01", "2025-01", "2025-02", "2025-04"],
                "is_weekend": [True, True, False, True],
                "discount_tier": ["Low", "Low", "None", "Medium"],
            }
        )

    def test_milestone4_kpis_and_groupings(self) -> None:
        kpis = calculate_all_kpis(self.df)

        self.assertEqual(kpis["total_transactions"], 4)
        self.assertEqual(kpis["total_revenue"], 2350.0)
        self.assertEqual(kpis["average_order_value"], 587.5)
        self.assertEqual(kpis["total_unique_customers"], 3)
        self.assertEqual(kpis["total_discount_amount"], 350.0)
        self.assertEqual(kpis["year_revenue"].to_dict(), {"2025": 2350.0})
        self.assertEqual(kpis["quarter_revenue"].to_dict(), {"Q1": 1550.0, "Q2": 800.0})

    def test_dashboard_payload_contains_source_derived_visualization_series(self) -> None:
        payload = build_dashboard_payload(self.df)

        self.assertEqual(payload["kpis"]["total_revenue"], 2350.0)
        self.assertEqual(payload["yearly"], [{"year": "2025", "revenue": 2350.0}])
        self.assertEqual(
            payload["quarterly"],
            [{"quarter": "Q1", "revenue": 1550.0}, {"quarter": "Q2", "revenue": 800.0}],
        )
        self.assertTrue(payload["monthly"])
        self.assertTrue(payload["categories"])
        self.assertTrue(payload["payment_methods"])
        self.assertTrue(payload["discount_distribution"])
        self.assertTrue(payload["order_value_distribution"])
        self.assertTrue(payload["weekday_weekend"])
        self.assertEqual(len(payload["transactions"]), 4)

    def test_payload_exports_to_frontend_data_location(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "dashboard-data.json"
            exported = export_dashboard_data(self.df, output)
            loaded = json.loads(exported.read_text(encoding="utf-8"))
            self.assertIn("kpis", loaded)
            self.assertIn("filters", loaded)
            self.assertEqual(len(loaded["transactions"]), 4)


if __name__ == "__main__":
    unittest.main()
