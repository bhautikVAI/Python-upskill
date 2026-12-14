# Topic 25 - Exercise part 2: sales rows grouped by month with groupby

from itertools import groupby

sales = [
    {"date": "2026-01-05", "product": "Laptop", "amount": 55000},
    {"date": "2026-02-11", "product": "Mouse", "amount": 700},
    {"date": "2026-01-20", "product": "Keyboard", "amount": 1500},
    {"date": "2026-03-02", "product": "Monitor", "amount": 12000},
    {"date": "2026-02-25", "product": "Laptop", "amount": 62000},
    {"date": "2026-01-28", "product": "Headphones", "amount": 2500},
    {"date": "2026-03-15", "product": "Mouse", "amount": 650},
]


def month_of(row):
    return row["date"][:7]       # "2026-01-05" -> "2026-01"


# groupby only groups rows that are NEXT TO each other.
# Without sorting first, the same month comes out more than once:
print("Without sorting first (wrong):")
for month, rows in groupby(sales, key=month_of):
    print(f"  {month}: {len(list(rows))} sale(s)")
print()

print("Sorted by month first (right):")
sales_sorted = sorted(sales, key=month_of)
for month, rows in groupby(sales_sorted, key=month_of):
    rows = list(rows)            # rows is an iterator, I need it two times so make it a list
    total = sum(row["amount"] for row in rows)
    products = ", ".join(row["product"] for row in rows)
    print(f"  {month}: {len(rows)} sales, total Rs. {total:>7,}  ({products})")
