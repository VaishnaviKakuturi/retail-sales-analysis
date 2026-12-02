# Retail Sales Profitability Analysis (SQL + Python)

## Business question

A retailer made about **$14.9M in sales** and **$1.52M in profit** (10.2% margin) over 2009–2012, yet **51% of order lines lost money**. Which products and conditions drive the losses, and what should the business look at first?

## Key findings

| # | Finding | Evidence |
|---|---|---|
| 1 | **Tables and Bookcases lose money overall.** | Tables: -$99K profit on $1.90M sales (-5.2% margin). Bookcases: -$34K on $0.82M (-4.1%). Together they are about 18% of sales. |
| 2 | **The losses are broad, not a few bad products.** | 32 of 42 Tables products and 19 of 30 Bookcases products lose money. |
| 3 | **Shipping cost and discounts do not explain them.** | Shipping is about 1% of sales on these items. Correlation of profit with shipping cost is -0.02 and with discount is -0.04. |
| 4 | **Technology and Office Supplies carry the profit.** | Telephones, Office Machines and Binders each earn about $310K. Binders have a 30% margin. |
| 5 | **Margin slips on higher discounts.** | Margin falls from 12.4% (0–2% discount) to 7.5% (9%+), and loss-making lines rise from 47% to 56%. |
| 6 | **No growth.** | Sales were $4.21M in 2009 and $3.72M in 2012; the 2012 margin (9.2%) is the lowest of the four years. |

![Profit by sub-category](output/profit_by_subcategory.png)

## Recommendation

1. Audit **pricing and unit cost for Tables and Bookcases** first. The data points away from shipping and discounts, so the likely causes are list price versus supplier cost.
2. Review the 51 loss-making products in those two sub-categories. Reprice, renegotiate supplier cost, or drop them.
3. Cap discounts above 8% unless the product has a healthy margin.

## Limits of this analysis

- The dataset has no product cost column, so I can show *where* money is lost but cannot prove *why*. Finding 3 rules out two causes; cost versus price is the remaining hypothesis to test with cost data.
- It is a public sample dataset, so results describe this data and not a real company.
- Findings come from correlation and group totals, not an experiment.

## How it works

1. `analysis.py` loads and cleans the CSV (snake_case columns, ISO dates, uniqueness check on `row_id`).
2. It loads the data into an in-memory SQLite table and runs every query in `sql/queries.sql`.
3. Results are saved to `output/` as CSV files and charts.

## Run it

```bash
pip install pandas matplotlib
python analysis.py
```

## Project structure

```
data/superstore_sales.csv   raw data (8,399 order lines, 21 columns)
sql/queries.sql             all SQL, one named query per question
analysis.py                 cleaning, query runner, charts
output/                     result tables (CSV) and charts (PNG)
```

## Data source

[curran/data superstoreSales.csv](https://github.com/curran/data/tree/gh-pages/superstoreSales), a public sample retail dataset.

## Tools

Python (pandas, matplotlib), SQL (SQLite, CTEs, CASE, aggregates).
