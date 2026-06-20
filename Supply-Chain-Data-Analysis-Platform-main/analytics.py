"""
analytics.py
Generates all charts and saves them to the outputs/ folder.
Each function = one insight = one chart.
"""

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

# Clean style
sns.set_theme(style="whitegrid")
COLORS = ["#1a1a2e", "#0f3460", "#16213e", "#533483", "#e94560", "#2b8a3e"]


def plot_revenue_by_category(df):
    """Bar chart — revenue per product category."""
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(df["category"], df["total_revenue"] / 1000,
                  color=COLORS[:len(df)], edgecolor="white", linewidth=0.5)
    ax.bar_label(bars, labels=[f"₹{v/1000:.0f}K" for v in df["total_revenue"]], padding=5, fontsize=9)
    ax.set_title("Total Revenue by Product Category", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Category")
    ax.set_ylabel("Revenue (₹ Thousands)")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{x:.0f}K"))
    plt.tight_layout()
    plt.savefig("outputs/01_revenue_by_category.png", dpi=150)
    plt.close()
    print("Saved: 01_revenue_by_category.png")


def plot_monthly_trend(df):
    """Line chart — monthly revenue and order trend."""
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax2 = ax1.twinx()

    ax1.plot(df["month"], df["revenue"] / 1000, color=COLORS[0],
             marker="o", linewidth=2.5, label="Revenue (₹K)")
    ax2.bar(df["month"], df["orders"], color=COLORS[4],
            alpha=0.3, label="Orders")

    ax1.set_title("Monthly Revenue & Order Trend (2024)", fontsize=14, fontweight="bold", pad=15)
    ax1.set_xlabel("Month")
    ax1.set_ylabel("Revenue (₹ Thousands)", color=COLORS[0])
    ax2.set_ylabel("Number of Orders", color=COLORS[4])
    plt.xticks(rotation=45, ha="right")

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

    plt.tight_layout()
    plt.savefig("outputs/02_monthly_trend.png", dpi=150)
    plt.close()
    print("Saved: 02_monthly_trend.png")


def plot_top_products(df):
    """Horizontal bar — top 5 products by revenue."""
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(df["product"], df["total_revenue"] / 1000,
                   color=COLORS[:len(df)], edgecolor="white")
    ax.bar_label(bars, labels=[f"₹{v/1000:.0f}K" for v in df["total_revenue"]],
                 padding=5, fontsize=9)
    ax.set_title("Top 5 Products by Revenue", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Revenue (₹ Thousands)")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig("outputs/03_top_products.png", dpi=150)
    plt.close()
    print("Saved: 03_top_products.png")


def plot_delivery_performance(df):
    """Grouped bar — on-time delivery % per warehouse."""
    fig, ax = plt.subplots(figsize=(9, 5))
    x = range(len(df))
    bars = ax.bar(x, df["on_time_pct"], color=COLORS[:len(df)],
                  edgecolor="white", linewidth=0.5)
    ax.bar_label(bars, labels=[f"{v}%" for v in df["on_time_pct"]], padding=5, fontsize=9)
    ax.axhline(y=70, color="red", linestyle="--", linewidth=1, label="70% target")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["warehouse"])
    ax.set_title("On-Time Delivery Performance by Warehouse", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Warehouse")
    ax.set_ylabel("On-Time Delivery %")
    ax.set_ylim(0, 100)
    ax.legend()
    plt.tight_layout()
    plt.savefig("outputs/04_delivery_performance.png", dpi=150)
    plt.close()
    print("Saved: 04_delivery_performance.png")


def plot_delays_by_day(df):
    """Bar chart — average delivery days per day of week."""
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    df["day_of_week"] = pd.Categorical(df["day_of_week"], categories=day_order, ordered=True)
    df = df.sort_values("day_of_week")

    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#e94560" if d == "Monday" else "#1a1a2e" for d in df["day_of_week"]]
    bars = ax.bar(df["day_of_week"], df["avg_delivery_days"],
                  color=colors, edgecolor="white")
    ax.bar_label(bars, labels=[f"{v}d" for v in df["avg_delivery_days"]], padding=5, fontsize=9)
    ax.set_title("Average Delivery Days by Day of Week\n(Monday delays highlighted)",
                 fontsize=13, fontweight="bold", pad=15)
    ax.set_xlabel("Day of Week")
    ax.set_ylabel("Avg Delivery Days")
    plt.tight_layout()
    plt.savefig("outputs/05_delays_by_day.png", dpi=150)
    plt.close()
    print("Saved: 05_delays_by_day.png")


def plot_supplier_performance(df):
    """Scatter plot — supplier on-time % vs avg delivery days."""
    fig, ax = plt.subplots(figsize=(8, 5))
    scatter = ax.scatter(df["avg_delivery_days"], df["on_time_pct"],
                         s=df["total_orders"] * 5, c=COLORS[:len(df)], alpha=0.8, edgecolors="white")
    for _, row in df.iterrows():
        ax.annotate(row["supplier"],
                    (row["avg_delivery_days"], row["on_time_pct"]),
                    textcoords="offset points", xytext=(8, 4), fontsize=9)
    ax.set_title("Supplier Performance: Speed vs Reliability", fontsize=14, fontweight="bold", pad=15)
    ax.set_xlabel("Avg Delivery Days (lower = better)")
    ax.set_ylabel("On-Time Delivery % (higher = better)")
    ax.axhline(y=70, color="red", linestyle="--", linewidth=1, alpha=0.5)
    plt.tight_layout()
    plt.savefig("outputs/06_supplier_performance.png", dpi=150)
    plt.close()
    print("Saved: 06_supplier_performance.png")


def plot_warehouse_revenue_share(df):
    """Pie chart — revenue share by warehouse."""
    fig, ax = plt.subplots(figsize=(7, 6))
    wedges, texts, autotexts = ax.pie(
        df["revenue"],
        labels=df["warehouse"],
        autopct="%1.1f%%",
        colors=COLORS[:len(df)],
        startangle=140,
        pctdistance=0.82,
    )
    for t in autotexts:
        t.set_fontsize(9)
        t.set_color("white")
    ax.set_title("Revenue Share by Warehouse", fontsize=14, fontweight="bold", pad=15)
    plt.tight_layout()
    plt.savefig("outputs/07_warehouse_revenue_share.png", dpi=150)
    plt.close()
    print("Saved: 07_warehouse_revenue_share.png")
