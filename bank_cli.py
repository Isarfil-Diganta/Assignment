import argparse
from decimal import Decimal
from bank import BankAccount, load_transactions, apply_all


def main():
    parser = argparse.ArgumentParser(description="Bank Account CLI")
    parser.add_argument("--owner", required=True, help="Owner name")
    parser.add_argument("--balance", required=True, help="Starting balance (decimal)")
    parser.add_argument("--from-csv", help="CSV file path with transactions")

    args = parser.parse_args()

    account = BankAccount(owner=args.owner, balance=Decimal(args.balance))

    if args.from_csv:
        try:
            txns = load_transactions(args.from_csv)
            apply_all(account, txns)
        except Exception as e:
            print(f"Error: {e}")
            return

    print(f"Statement for {account.owner}")
    print(f"{'Idx':<4}{'Type':<10}{'Amount':>12}{'Balance':>12}  Note")
    print("-" * 55)
    for idx, ttype, amount, bal, note in account.statement():
        print(f"{idx:<4}{ttype:<10}{amount:>12.2f}{bal:>12.2f}  {note}")
    print("-" * 55)
    print(f"Final Balance: {account.balance:.2f}")


if __name__ == "__main__":
    main()
