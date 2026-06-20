"""
main.py
Supply Chain Data Analysis — Main Runner
Run this file to execute the full analysis pipeline.

Pipeline:
  1. Generate dataset (if not already present)
  2. Load into SQLite database
  3. Run SQL queries
  4. Generate charts
  5. Print summary report
"""

import os
import pandas as pd
from database import SupplyChainDB
from analytics import (
    plot_revenue_by_category,
    plot_monthly_trend,
    plot_top_products,
    plot_delivery_performance,
    plot_delays_by_day,
    plot_supplier_performance,
    plot_warehouse_revenue_share,
)

# ── Step 1: Generate data if not present ─────────────────────────────────────
if not os.path.exists("data/orders.csv"):
    print("Generating dataset...")
    import generate_data  # runs automatically on import

# ── Step 2: Load into SQLite ──────────────────────────────────────────────────
print("\n" + "="*55)
print("   SUPPLY CHAIN DATA ANALYSIS PLATFORM")
print("="*55)

db = SupplyChainDB()
db.load_from_csv()

# ── Step 3: Run SQL queries ───────────────────────────────────────────────────
print("\n📦 REVENUE BY CATEGORY")
print("-"*55)
cat_df = db.total_revenue_by_category()
print(cat_df.to_string(index=False))

print("\n📅 MONTHLY REVENUE TREND")
print("-"*55)
monthly_df = db.monthly_revenue_trend()
print(monthly_df[["month", "orders", "revenue", "units_sold"]].to_string(index=False))

print("\n🏆 TOP 5 PRODUCTS BY REVENUE")
print("-"*55)
top_df = db.top_products_by_revenue()
print(top_df.to_string(index=False))

print("\n🚚 DELIVERY PERFORMANCE BY WAREHOUSE")
print("-"*55)
delivery_df = db.delivery_performance_by_warehouse()
print(delivery_df.to_string(index=False))

print("\n📆 DELIVERY DELAYS BY DAY OF WEEK")
print("-"*55)
delays_df = db.delays_by_day_of_week()
print(delays_df.to_string(index=False))

print("\n🤝 SUPPLIER PERFORMANCE")
print("-"*55)
supplier_df = db.supplier_performance()
print(supplier_df.to_string(index=False))

print("\n⚠️  STOCK SHORTAGE ANALYSIS")
print("-"*55)
stock_df = db.stock_shortage_analysis()
print(stock_df.to_string(index=False))

print("\n🏭 WAREHOUSE REVENUE SHARE")
print("-"*55)
warehouse_df = db.warehouse_revenue_share()
print(warehouse_df.to_string(index=False))

# ── Step 4: Generate charts ───────────────────────────────────────────────────
print("\n📊 GENERATING CHARTS...")
print("-"*55)
plot_revenue_by_category(cat_df)
plot_monthly_trend(monthly_df)
plot_top_products(top_df)
plot_delivery_performance(delivery_df)
plot_delays_by_day(delays_df)
plot_supplier_performance(supplier_df)
plot_warehouse_revenue_share(warehouse_df)

# ── Step 5: Summary insights ──────────────────────────────────────────────────
print("\n" + "="*55)
print("   KEY INSIGHTS")
print("="*55)

total_revenue   = cat_df["total_revenue"].sum()
total_orders    = cat_df["total_orders"].sum()
best_category   = cat_df.iloc[0]["category"]
best_warehouse  = delivery_df.iloc[0]["warehouse"]
worst_warehouse = delivery_df.iloc[-1]["warehouse"]
best_supplier   = supplier_df.iloc[0]["supplier"]
peak_month      = monthly_df.loc[monthly_df["revenue"].idxmax(), "month"]

print(f"  Total Revenue   : ₹{total_revenue:,.0f}")
print(f"  Total Orders    : {total_orders}")
print(f"  Best Category   : {best_category} (highest revenue)")
print(f"  Peak Month      : {peak_month}")
print(f"  Best Warehouse  : {best_warehouse} (highest on-time delivery)")
print(f"  Needs Attention : {worst_warehouse} (lowest on-time delivery)")
print(f"  Best Supplier   : {best_supplier} (most reliable)")
print(f"\n  📁 Charts saved to: outputs/")
print("="*55)

db.close()
