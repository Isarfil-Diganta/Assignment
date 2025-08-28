# assignments/expenses.py
import csv
from pathlib import Path
from typing import List, Dict, Tuple


def load_expenses(path: str) -> Tuple[List[Dict], int]:
    expenses = []
    skipped = 0

    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with file_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                amount = float(row.get("amount", "").strip())
                category = row.get("category", "").strip()
                date = row.get("date", "").strip() or None

                if not category or amount < 0:
                    raise ValueError

                expenses.append({
                    "category": category,
                    "amount": amount,
                    "date": date
                })
            except Exception:
                skipped += 1

    return expenses, skipped


def sum_by_category(rows: List[Dict]) -> Dict[str, float]:
    totals: Dict[str, float] = {}
    for row in rows:
        cat = row["category"]
        amt = row["amount"]
        totals[cat] = totals.get(cat, 0.0) + amt
    return totals
