import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import pandas as pd

from sales_report import SalesSummary, calculate_summary, format_report, load_sales


class SalesReportTests(unittest.TestCase):
    def test_sample(self):
        path = Path(__file__).resolve().parents[1] / "data/sample_sales.csv"
        self.assertEqual(calculate_summary(load_sales(path)), SalesSummary(Decimal("1424.90"), 11))

    def test_excel(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sales.xlsx"
            pd.DataFrame({"Valor Final": [10.25, 30.50], "Quantidade": [1, 3]}).to_excel(path, index=False)
            self.assertEqual(calculate_summary(load_sales(path)), SalesSummary(Decimal("40.75"), 4))

    def test_missing_columns(self):
        with self.assertRaisesRegex(ValueError, "Missing columns"):
            calculate_summary(pd.DataFrame({"Quantidade": [1]}))

    def test_invalid_quantity(self):
        with self.assertRaisesRegex(ValueError, "non-negative integer"):
            calculate_summary(pd.DataFrame({"Valor Final": ["15.20"], "Quantidade": ["1.5"]}))

    def test_invalid_revenue(self):
        with self.assertRaisesRegex(ValueError, "Invalid Valor Final"):
            calculate_summary(pd.DataFrame({"Valor Final": ["unknown"], "Quantidade": ["1"]}))

    def test_report(self):
        report = format_report(SalesSummary(Decimal("1424.90"), 11))
        self.assertIn("Revenue: BRL 1,424.90", report)
        self.assertIn("Units sold: 11", report)


if __name__ == "__main__":
    unittest.main()
