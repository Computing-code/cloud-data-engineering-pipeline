"""Minimal batch ETL with validation and reject handling."""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw_orders.csv"
OUT = ROOT / "output"

def transform(rows):
    accepted, rejected = [], []
    for row in rows:
        reasons = []
        if not row.get("order_id"): reasons.append("missing_order_id")
        if not row.get("order_date"): reasons.append("missing_order_date")
        try:
            parsed_date = date.fromisoformat(row["order_date"])
        except (ValueError, TypeError):
            parsed_date = None
            reasons.append("invalid_order_date")
        try:
            quantity = int(row["quantity"])
            if quantity <= 0: reasons.append("quantity_must_be_positive")
        except (ValueError, TypeError):
            quantity = 0
            reasons.append("invalid_quantity")
        try:
            price = Decimal(row["unit_price"])
            if price < 0: reasons.append("price_must_not_be_negative")
        except (InvalidOperation, TypeError):
            price = Decimal("0")
            reasons.append("invalid_unit_price")
        if reasons:
            rejected.append({**row, "reject_reason": ";".join(reasons)})
        else:
            accepted.append({
                "order_id": row["order_id"],
                "order_date": parsed_date.isoformat(),
                "customer_id": row["customer_id"],
                "sku": row["sku"],
                "quantity": quantity,
                "unit_price": str(price.quantize(Decimal("0.01"))),
                "line_amount": str((price * quantity).quantize(Decimal("0.01"))),
            })
    return accepted, rejected

def run(raw_path=RAW, output_dir=OUT):
    with open(raw_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    accepted, rejected = transform(rows)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "curated_orders.csv", accepted,
              ["order_id","order_date","customer_id","sku","quantity","unit_price","line_amount"])
    write_csv(output_dir / "rejected_orders.csv", rejected,
              list(rows[0].keys()) + ["reject_reason"] if rows else ["reject_reason"])
    print(f"Rows read: {len(rows)} | accepted: {len(accepted)} | rejected: {len(rejected)}")
    return accepted, rejected

def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    run()
