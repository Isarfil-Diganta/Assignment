import argparse
import sys
from files_io import load_expenses, sum_by_category


def main():
    parser = argparse.ArgumentParser(description="Expense Summarizer CLI")
    parser.add_argument("--path", required=True, help="Path to CSV file")
    parser.add_argument("--sort", choices=["amount_asc", "amount_desc", "category"],
                        default="amount_desc", help="Sort order")
    parser.add_argument("--top", type=int, help="Show only top N categories")
    parser.add_argument("--filter", help='Filter by category, e.g. category=food')

    args = parser.parse_args()

    try:
        rows, skipped = load_expenses(args.path)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if skipped:
        print(f"⚠️ Skipped {skipped} bad row(s).")

    # Optional filter
    if args.filter:
        if args.filter.startswith("category="):
            cat_name = args.filter.split("=", 1)[1]
            rows = [r for r in rows if r["category"] == cat_name]

    totals = sum_by_category(rows)

    # Convert dict to list of tuples
    results = [(cat, amt) for cat, amt in totals.items()]

    # Sorting
    if args.sort == "category":
        results.sort(key=lambda x: x[0])
    elif args.sort == "amount_asc":
        results.sort(key=lambda x: x[1])
    else:  # amount_desc
        results.sort(key=lambda x: x[1], reverse=True)

    # Top N
    if args.top:
        results = results[:args.top]

    # Print table
    print(f"{'category':<10} {'total':>10}")
    for cat, amt in results:
        print(f"{cat:<10} {amt:>10.2f}")


if __name__ == "__main__":
    main()
