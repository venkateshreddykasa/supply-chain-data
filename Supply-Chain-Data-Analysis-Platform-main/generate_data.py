"""
generate_data.py
Generates a realistic supply chain dataset and saves it to data/orders.csv
Run this first before anything else.
"""

import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

PRODUCTS = [
    ("SKU001", "Laptop",          "Electronics",  45000),
    ("SKU002", "Wireless Mouse",  "Electronics",  800),
    ("SKU003", "Office Chair",    "Furniture",    8000),
    ("SKU004", "Notebook Pack",   "Stationery",   150),
    ("SKU005", "USB Hub",         "Electronics",  1200),
    ("SKU006", "Desk Lamp",       "Furniture",    600),
    ("SKU007", "Pen Set",         "Stationery",   80),
    ("SKU008", "Monitor",         "Electronics",  18000),
    ("SKU009", "Keyboard",        "Electronics",  2500),
    ("SKU010", "Stapler",         "Stationery",   200),
]

WAREHOUSES = ["Chennai", "Mumbai", "Delhi", "Bengaluru", "Hyderabad"]
SUPPLIERS  = ["Supplier A", "Supplier B", "Supplier C", "Supplier D"]
CUSTOMERS  = [f"Customer_{i:03d}" for i in range(1, 51)]
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

start_date = datetime(2024, 1, 1)
end_date   = datetime(2024, 12, 31)

rows = []
for i in range(1, 501):
    sku, product, category, unit_price = random.choice(PRODUCTS)
    order_date    = random_date(start_date, end_date)
    quantity      = random.randint(1, 50)
    warehouse     = random.choice(WAREHOUSES)
    supplier      = random.choice(SUPPLIERS)
    customer      = random.choice(CUSTOMERS)

    # Delivery delay: Mondays tend to have more delays (realistic)
    day_of_week = order_date.strftime("%A")
    if day_of_week == "Monday":
        delivery_days = random.randint(4, 10)
    else:
        delivery_days = random.randint(1, 7)

    delivery_date = order_date + timedelta(days=delivery_days)
    on_time       = "Yes" if delivery_days <= 5 else "No"
    revenue       = round(unit_price * quantity, 2)

    # Simulate some stock shortage situations
    stock_available = random.randint(0, 100)
    status = "Fulfilled" if stock_available >= quantity else "Partial"

    rows.append({
        "order_id":        f"ORD{i:04d}",
        "order_date":      order_date.strftime("%Y-%m-%d"),
        "day_of_week":     day_of_week,
        "month":           order_date.strftime("%B"),
        "month_num":       order_date.month,
        "sku":             sku,
        "product":         product,
        "category":        category,
        "unit_price":      unit_price,
        "quantity":        quantity,
        "revenue":         revenue,
        "warehouse":       warehouse,
        "supplier":        supplier,
        "customer":        customer,
        "delivery_days":   delivery_days,
        "delivery_date":   delivery_date.strftime("%Y-%m-%d"),
        "on_time_delivery": on_time,
        "stock_available": stock_available,
        "order_status":    status,
    })

df = pd.DataFrame(rows)
df.to_csv("data/orders.csv", index=False)
print(f"Dataset generated: {len(df)} orders saved to data/orders.csv")
print(df.head())
