"""
database.py
Loads the CSV dataset into SQLite and provides SQL-based analysis functions.
This shows SQL skills clearly — every analysis uses a real SQL query.
"""

import sqlite3
import pandas as pd


class SupplyChainDB:
    """Manages the SQLite database for supply chain data."""

    def __init__(self, db_path="data/supply_chain.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        print(f"Database connected: {db_path}")

    def load_from_csv(self, csv_path="data/orders.csv"):
        """Load CSV data into SQLite orders table."""
        df = pd.read_csv(csv_path)
        df.to_sql("orders", self.conn, if_exists="replace", index=False)
        print(f"Loaded {len(df)} records into 'orders' table.")

    def query(self, sql, params=()):
        """Run any SQL query and return a DataFrame."""
        return pd.read_sql_query(sql, self.conn, params=params)

    # ── SQL Analysis Queries ─────────────────────────────────────────────────

    def total_revenue_by_category(self):
        return self.query("""
            SELECT category,
                   COUNT(order_id)      AS total_orders,
                   SUM(revenue)         AS total_revenue,
                   ROUND(AVG(revenue), 2) AS avg_order_value
            FROM orders
            GROUP BY category
            ORDER BY total_revenue DESC
        """)

    def monthly_revenue_trend(self):
        return self.query("""
            SELECT month_num,
                   month,
                   COUNT(order_id)  AS orders,
                   SUM(revenue)     AS revenue,
                   SUM(quantity)    AS units_sold
            FROM orders
            GROUP BY month_num, month
            ORDER BY month_num
        """)

    def top_products_by_revenue(self, top_n=5):
        return self.query(f"""
            SELECT product,
                   sku,
                   COUNT(order_id)        AS total_orders,
                   SUM(quantity)          AS units_sold,
                   SUM(revenue)           AS total_revenue
            FROM orders
            GROUP BY product, sku
            ORDER BY total_revenue DESC
            LIMIT {top_n}
        """)

    def delivery_performance_by_warehouse(self):
        return self.query("""
            SELECT warehouse,
                   COUNT(order_id)                          AS total_orders,
                   SUM(CASE WHEN on_time_delivery = 'Yes'
                            THEN 1 ELSE 0 END)              AS on_time,
                   ROUND(
                       100.0 * SUM(CASE WHEN on_time_delivery = 'Yes'
                                        THEN 1 ELSE 0 END)
                       / COUNT(order_id), 1
                   )                                        AS on_time_pct,
                   ROUND(AVG(delivery_days), 1)             AS avg_delivery_days
            FROM orders
            GROUP BY warehouse
            ORDER BY on_time_pct DESC
        """)

    def delays_by_day_of_week(self):
        return self.query("""
            SELECT day_of_week,
                   COUNT(order_id)                              AS total_orders,
                   SUM(CASE WHEN on_time_delivery = 'No'
                            THEN 1 ELSE 0 END)                  AS delayed,
                   ROUND(AVG(delivery_days), 1)                 AS avg_delivery_days
            FROM orders
            GROUP BY day_of_week
            ORDER BY avg_delivery_days DESC
        """)

    def supplier_performance(self):
        return self.query("""
            SELECT supplier,
                   COUNT(order_id)                           AS total_orders,
                   ROUND(AVG(delivery_days), 1)              AS avg_delivery_days,
                   SUM(CASE WHEN on_time_delivery = 'Yes'
                            THEN 1 ELSE 0 END)               AS on_time_orders,
                   ROUND(
                       100.0 * SUM(CASE WHEN on_time_delivery = 'Yes'
                                        THEN 1 ELSE 0 END)
                       / COUNT(order_id), 1
                   )                                         AS on_time_pct,
                   SUM(revenue)                              AS total_revenue
            FROM orders
            GROUP BY supplier
            ORDER BY on_time_pct DESC
        """)

    def stock_shortage_analysis(self):
        return self.query("""
            SELECT product,
                   COUNT(order_id)                                  AS total_orders,
                   SUM(CASE WHEN order_status = 'Partial'
                            THEN 1 ELSE 0 END)                      AS shortage_orders,
                   ROUND(
                       100.0 * SUM(CASE WHEN order_status = 'Partial'
                                        THEN 1 ELSE 0 END)
                       / COUNT(order_id), 1
                   )                                                AS shortage_pct
            FROM orders
            GROUP BY product
            ORDER BY shortage_pct DESC
        """)

    def warehouse_revenue_share(self):
        return self.query("""
            SELECT warehouse,
                   SUM(revenue)                              AS revenue,
                   ROUND(100.0 * SUM(revenue) /
                       (SELECT SUM(revenue) FROM orders), 1) AS revenue_share_pct
            FROM orders
            GROUP BY warehouse
            ORDER BY revenue DESC
        """)

    def close(self):
        self.conn.close()
        print("Database connection closed.")
