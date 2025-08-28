import pytest
from decimal import Decimal
from bank import BankAccount, apply_all


def test_happy_path():
    acct = BankAccount("Alice", Decimal("100.00"))
    txns = [
        {"type": "deposit", "amount": "50.00", "note": "top-up"},
        {"type": "withdraw", "amount": "25.00", "note": "coffee"},
    ]
    apply_all(acct, txns)
    assert acct.balance == Decimal("125.00")
    assert len(acct.statement()) == 2


def test_overdraft_failfast():
    acct = BankAccount("Bob", Decimal("100.00"))
    txns = [
        {"type": "withdraw", "amount": "150.00", "note": "oops"},
        {"type": "deposit", "amount": "50.00", "note": "later"},
    ]
    with pytest.raises(ValueError, match="insufficient funds"):
        apply_all(acct, txns)
    assert acct.balance == Decimal("100.00")  # unchanged


def test_invalid_type():
    acct = BankAccount("Eve", Decimal("50.00"))
    with pytest.raises(ValueError, match="Invalid transaction type"):
        acct.apply({"type": "gift", "amount": "10.00", "note": "invalid"})


def test_rounding():
    acct = BankAccount("Carol", Decimal("0.00"))
    acct.apply({"type": "deposit", "amount": "10.005", "note": "rounding"})
    assert acct.balance == Decimal("10.01")
