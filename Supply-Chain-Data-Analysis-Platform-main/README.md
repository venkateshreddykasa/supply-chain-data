# Supply Chain Data Analysis Platform
A Python + SQL data analysis project that simulates and analyzes real-world supply chain operations — covering revenue trends, delivery performance, supplier reliability, and stock shortage detection.

---

## What This Project Does

Analyzes 500 supply chain orders across multiple warehouses, suppliers, and product categories to answer key business questions:

- Which product category generates the most revenue?
- Which warehouse delivers on time most consistently?
- Which day of the week has the most delivery delays?
- Which suppliers are most reliable?
- Which products face the most stock shortages?

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Pandas | Data loading, cleaning, manipulation |
| SQLite | Storing data and running SQL queries |
| Matplotlib | Charts and visualizations |
| Seaborn | Styled chart themes |

---

## Project Structure

```
supply_chain_analysis/
├── generate_data.py    # Generates realistic 500-order dataset
├── database.py         # SQLite manager with SQL analysis queries
├── analytics.py        # Chart generation functions
├── main.py             # Main runner — executes full pipeline
├── data/
│   ├── orders.csv      # Generated dataset
│   └── supply_chain.db # SQLite database
├── outputs/            # All generated charts saved here
│   ├── 01_revenue_by_category.png
│   ├── 02_monthly_trend.png
│   ├── 03_top_products.png
│   ├── 04_delivery_performance.png
│   ├── 05_delays_by_day.png
│   ├── 06_supplier_performance.png
│   └── 07_warehouse_revenue_share.png
└── requirements.txt
```

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/newbie2301/supply-chain-analysis
cd supply-chain-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline
python main.py
```

That's it. The dataset is auto-generated, loaded into SQLite, analyzed with SQL queries, and charts are saved to `outputs/`.

---

## Key Findings (Sample Output)

- **Electronics** dominates revenue at ₹8.08 Cr (88% of total)
- **Monday orders** have the highest average delivery time (6.9 days vs 3.6 on Saturday)
- **Hyderabad warehouse** leads with 77.2% on-time delivery rate
- **Bengaluru warehouse** needs attention — only 63.5% on-time
- **Supplier B** is the most reliable (75.6% on-time, fastest avg delivery)
- **Laptops** face the highest stock shortage rate (30% of orders unfulfilled)

---

## SQL Queries Used

Every analysis is powered by a real SQL query. Examples:

```sql
-- On-time delivery % per warehouse
SELECT warehouse,
       ROUND(100.0 * SUM(CASE WHEN on_time_delivery = 'Yes' THEN 1 ELSE 0 END)
             / COUNT(order_id), 1) AS on_time_pct
FROM orders
GROUP BY warehouse
ORDER BY on_time_pct DESC;

-- Revenue by category
SELECT category, SUM(revenue) AS total_revenue
FROM orders
GROUP BY category
ORDER BY total_revenue DESC;
```

---

## Author
**Fatin Ahmed**
B.Tech CSE (AI & ML) — SRM Institute of Science and Technology, Kattankulathur
- GitHub: [github.com/newbie2301](https://github.com/newbie2301)
- LinkedIn: [linkedin.com/in/fatin-ahmed-94506a375](https://linkedin.com/in/fatin-ahmed-94506a375)
