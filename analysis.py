"""Retail sales profitability analysis.

Loads the CSV, cleans it, loads it into an in-memory SQLite database, runs the
queries in sql/queries.sql and saves result tables and charts.

Run from the repo root:  python analysis.py
"""
import re
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "superstore_sales.csv"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)


def load_and_clean() -> pd.DataFrame:
    # The file is not UTF-8; latin1 reads it without errors.
    df = pd.read_csv(DATA, encoding="latin1")

    # Snake_case column names so they are easy to use in SQL.
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    df = df.rename(
        columns={
            "product_category": "category",
            "product_sub_category": "sub_category",
        }
    )

    # Dates are M/D/YYYY. Store as ISO text so SQLite can sort and slice them.
    for col in ["order_date", "ship_date"]:
        df[col] = pd.to_datetime(df[col], format="%m/%d/%Y").dt.strftime("%Y-%m-%d")

    # Checks: no duplicate rows, and product_base_margin has some nulls we do not use.
    assert df["row_id"].is_unique
    return df


def run_queries(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    con = sqlite3.connect(":memory:")
    df.to_sql("orders", con, index=False)

    sql = (ROOT / "sql" / "queries.sql").read_text()
    blocks = re.split(r"^-- name:\s*(\w+)\s*$", sql, flags=re.MULTILINE)
    results = {}
    for name, body in zip(blocks[1::2], blocks[2::2]):
        results[name] = pd.read_sql_query(body, con)
        results[name].to_csv(OUT / f"{name}.csv", index=False)
    return results


def make_charts(r: dict[str, pd.DataFrame]) -> None:
    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

    # 1. Profit by sub-category
    sub = r["profit_by_subcategory"].sort_values("profit")
    colors = ["#c0392b" if p < 0 else "#2c7fb8" for p in sub["profit"]]
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(sub["sub_category"], sub["profit"] / 1000, color=colors)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlabel("Total profit (thousands)")
    ax.set_title("Profit by sub-category: Tables and Bookcases lose money")
    fig.tight_layout()
    fig.savefig(OUT / "profit_by_subcategory.png", dpi=150)
    plt.close(fig)

    # 2. Margin by ship mode
    ship = r["shipping_cost_share"]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(ship["ship_mode"], ship["margin_pct"],
           color=["#c0392b" if m < 0 else "#2c7fb8" for m in ship["margin_pct"]])
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_ylabel("Profit margin (%)")
    ax.set_title("Profit margin by ship mode")
    fig.tight_layout()
    fig.savefig(OUT / "margin_by_ship_mode.png", dpi=150)
    plt.close(fig)

    # 3. Yearly sales and profit
    yr = r["yearly_trend"]
    fig, ax = plt.subplots(figsize=(7, 4))
    x = range(len(yr))
    ax.bar([i - 0.2 for i in x], yr["sales"] / 1e6, width=0.4, label="Sales", color="#9ecae1")
    ax.bar([i + 0.2 for i in x], yr["profit"] / 1e6, width=0.4, label="Profit", color="#2c7fb8")
    ax.set_xticks(list(x))
    ax.set_xticklabels(yr["year"])
    ax.set_ylabel("Millions")
    ax.set_title("Sales and profit by year")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "yearly_trend.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    data = load_and_clean()
    results = run_queries(data)
    make_charts(results)
    pd.set_option("display.width", 200)
    for name, table in results.items():
        print(f"\n== {name} ==")
        print(table.to_string(index=False))
