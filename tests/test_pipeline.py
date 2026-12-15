import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pipeline import transform

class PipelineTests(unittest.TestCase):
    def test_valid_and_invalid_rows(self):
        rows = [
            {"order_id":"A1","order_date":"2026-12-01","customer_id":"C1","sku":"S1","quantity":"2","unit_price":"10.25"},
            {"order_id":"A2","order_date":"bad","customer_id":"C2","sku":"S2","quantity":"0","unit_price":"-1"},
        ]
        good, bad = transform(rows)
        self.assertEqual(len(good), 1)
        self.assertEqual(good[0]["line_amount"], "20.50")
        self.assertEqual(len(bad), 1)
        self.assertIn("invalid_order_date", bad[0]["reject_reason"])
        self.assertIn("quantity_must_be_positive", bad[0]["reject_reason"])

if __name__ == "__main__":
    unittest.main()
