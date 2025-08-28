from typing import List, Tuple
import csv
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
@dataclass
class BankAccount:
    owner: str
    balance: Decimal = field(default_factory=lambda: Decimal("0.00"))
    _transactions: List[Tuple[int, str, Decimal, Decimal, str]] = field(default_factory=list, init=False)

    def apply(self, transaction: dict) -> None:
        transaction_type = transaction.get("type")
        note = transaction.get("note", "")
        try:
            amount = Decimal(transaction.get("amount")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        except:
            raise ValueError(f"Invalid amount: {transaction.get('amount')}")

        if transaction_type == "deposit":
            self.balance += amount
        elif transaction_type == "withdraw":
            if self.balance < amount:
                raise ValueError("insufficient funds")
            self.balance -= amount
        else:
            raise ValueError(f"Invalid transaction type: {transaction_type}")

        self._transactions.append((
            len(self._transactions) + 1,
            transaction_type,
            amount,
            self.balance,
            note,
        ))

    def statement(self) -> List[Tuple[int, str, Decimal, Decimal, str]]:
        return list(self._transactions)



def load_transactions(csv_path: str) -> List[dict]:
    transaction = []
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            transaction.append({
                "type": row["type"].strip().lower(),
                "amount": row["amount"].strip(),
                "note": row.get("note","").strip(),
            })
    return transaction

def apply_all(account: BankAccount, transactions: List[dict]) -> None:
    for transaction in transactions:
        account.apply(transaction)
