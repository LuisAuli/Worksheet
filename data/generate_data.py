import csv
import os
import random
from datetime import date, timedelta

random.seed(42)

REGIONS = ["North", "South", "East", "West"]
REGION_W = [38, 20, 22, 20]

PRODUCTS = {
    "Electronics": [("Wireless Headphones", 129.0), ("Smartphone", 799.0), ("Bluetooth Speaker", 59.0), ("Laptop", 899.0)],
    "Clothing": [("T-Shirt", 19.9), ("Jeans", 59.0), ("Winter Jacket", 129.0), ("Sneakers", 89.0)],
    "Home & Garden": [("Garden Hose", 29.0), ("Table Lamp", 45.0), ("Plant Pot Set", 34.0), ("Cordless Drill", 119.0)],
    "Sports": [("Yoga Mat", 25.0), ("Dumbbell Set", 79.0), ("Running Shoes", 110.0), ("Football", 22.0)],
    "Groceries": [("Organic Coffee", 12.5), ("Olive Oil", 9.9), ("Pasta Pack", 2.5), ("Dark Chocolate", 3.9)],
}
CAT_W = [22, 24, 18, 14, 22]
QTY_W = [45, 28, 14, 8, 5]

START = date(2026, 11, 9)
DAYS = 30
TARGET = 1500

# daily weights: weekend +30%, mild upward trend
weights = []
for i in range(DAYS):
    d = START + timedelta(days=i)
    w = 1 + 0.25 * i / (DAYS - 1)
    if d.weekday() >= 5:
        w *= 1.3
    weights.append(w)
total_w = sum(weights)

counts = []
for w in weights:
    c = round(TARGET * w / total_w * random.uniform(0.85, 1.15))
    counts.append(max(c, 5))

rows = []
n = 0
for i, c in enumerate(counts):
    d = (START + timedelta(days=i)).isoformat()
    for _ in range(c):
        n += 1
        cat = random.choices(list(PRODUCTS), CAT_W)[0]
        prod, base = random.choice(PRODUCTS[cat])
        price = round(base * random.uniform(0.9, 1.1), 2)
        qty = random.choices([1, 2, 3, 4, 5], QTY_W)[0]
        rows.append([f"ORD-{n:05d}", d, random.choices(REGIONS, REGION_W)[0], cat, prod,
                     qty, f"{price:.2f}", f"{round(qty * price, 2):.2f}"])

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "orders.csv")
with open(out, "w", newline="", encoding="utf-8") as f:
    wr = csv.writer(f)
    wr.writerow(["order_id", "order_date", "region", "category", "product", "quantity", "unit_price", "revenue"])
    wr.writerows(rows)
print(f"Wrote {len(rows)} rows to {out}")
