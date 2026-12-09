import csv

records = [
    {"date": "2026-01-15", "category": "Food", "amount": 25.00},
    {"date": "2026-01-20", "category": "Transport", "amount": 15.50},
    {"date": "2026-02-05", "category": "Food", "amount": 40.00},
]

while True:
    choice = input("\n1. View  2. Delete  3. Category Totals  4. Monthly Totals  5. Export CSV  6. Exit\nChoice: ")

    if choice == "1":
        for i, r in enumerate(records, 1):
            print(f"{i}. {r['date']} | {r['category']} | ${r['amount']:.2f}")

    elif choice == "2":
        idx = int(input("Delete #: ")) - 1
        if 0 <= idx < len(records):
            print("Removed:", records.pop(idx))

    elif choice == "3":
        cat_totals = {}
        for r in records:
            cat_totals[r["category"]] = cat_totals.get(r["category"], 0) + r["amount"]
        for cat, total in cat_totals.items():
            print(f"{cat}: ${total:.2f}")

    elif choice == "4":
        month_totals = {}
        for r in records:
            month = r["date"][:7]
            month_totals[month] = month_totals.get(month, 0) + r["amount"]
        for month, total in month_totals.items():
            print(f"{month}: ${total:.2f}")

    elif choice == "5":
        with open("expenses.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["date", "category", "amount"])
            writer.writeheader()
            writer.writerows(records)
        print("Exported to expenses.csv")

    elif choice == "6":
        break



