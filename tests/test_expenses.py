# assignments/tests/test_expenses.py
import pytest
from files_io import sum_by_category


def test_sum_by_category_basic():
    rows = [
        {"category": "food", "amount": 10.0, "date": "2025-08-01"},
        {"category": "food", "amount": 20.0, "date": "2025-08-02"},
        {"category": "travel", "amount": 50.0, "date": "2025-08-03"},
    ]
    totals = sum_by_category(rows)
    assert totals["food"] == 30.0
    assert totals["travel"] == 50.0


def test_sum_by_category_empty():
    assert sum_by_category([]) == {}
