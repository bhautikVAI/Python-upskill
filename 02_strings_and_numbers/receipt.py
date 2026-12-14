# Topic 2 - Exercise: receipt printer
# prices are strings so Decimal gets the exact value (Decimal(0.1) would keep the float error)

from decimal import Decimal

shop_name = "city mart"
gst_rate = Decimal("0.05")

# (item name, price, quantity)
items = [
    ("Milk 500ml", "28.50", 2),
    ("Bread", "40.00", 1),
    ("Eggs (12 pcs)", "84.00", 1),
    ("Basmati Rice 1kg Premium", "62.75", 3),
    ("Tea Powder", "135.20", 1),
]

width = 40

print("=" * width)
print(shop_name.upper().center(width))
print("=" * width)
print(f"{'Item':<18}{'Qty':>4}{'Price':>8}{'Total':>10}")
print("-" * width)

subtotal = Decimal("0")

for name, price, qty in items:
    price = Decimal(price)
    line_total = price * qty
    subtotal += line_total

    # long names break the columns, so cut them to 17 characters
    short_name = name[:17]
    print(f"{short_name:<18}{qty:>4}{price:>8.2f}{line_total:>10.2f}")

gst = (subtotal * gst_rate).quantize(Decimal("0.01"))  # round to 2 decimal places
total = subtotal + gst

print("-" * width)
print(f"{'Subtotal':<30}{subtotal:>10.2f}")
print(f"{'GST 5%':<30}{gst:>10.2f}")
print(f"{'TOTAL (Rs.)':<30}{total:>10.2f}")
print("=" * width)
print("Thank you, visit again!".center(width))
