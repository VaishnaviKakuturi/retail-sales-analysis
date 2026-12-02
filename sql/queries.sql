-- Queries run by analysis.py against an in-memory SQLite table called `orders`.
-- Each block starts with "-- name: <query_name>".

-- name: overview
SELECT COUNT(*)                         AS order_lines,
       COUNT(DISTINCT order_id)         AS orders,
       ROUND(SUM(sales), 0)             AS total_sales,
       ROUND(SUM(profit), 0)            AS total_profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS profit_margin_pct,
       ROUND(100.0 * AVG(profit < 0), 1) AS pct_lines_losing_money
FROM orders;

-- name: profit_by_subcategory
SELECT sub_category,
       ROUND(SUM(sales), 0)  AS sales,
       ROUND(SUM(profit), 0) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct,
       ROUND(100.0 * AVG(profit < 0), 1)          AS pct_lines_losing_money
FROM orders
GROUP BY sub_category
ORDER BY profit;

-- name: shipping_cost_share
-- Shipping cost per order line as a share of sales, by ship mode.
SELECT ship_mode,
       COUNT(*)                                   AS order_lines,
       ROUND(100.0 * SUM(shipping_cost) / SUM(sales), 1) AS shipping_pct_of_sales,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1)        AS margin_pct
FROM orders
GROUP BY ship_mode
ORDER BY margin_pct;

-- name: tables_bookcases_by_ship_mode
SELECT sub_category,
       ship_mode,
       COUNT(*)              AS order_lines,
       ROUND(SUM(sales), 0)  AS sales,
       ROUND(SUM(profit), 0) AS profit,
       ROUND(100.0 * SUM(shipping_cost) / SUM(sales), 1) AS shipping_pct_of_sales
FROM orders
WHERE sub_category IN ('Tables', 'Bookcases')
GROUP BY sub_category, ship_mode
ORDER BY sub_category, profit;

-- name: loss_rate_by_discount_band
SELECT CASE
         WHEN discount < 0.03 THEN '0-2%'
         WHEN discount < 0.06 THEN '3-5%'
         WHEN discount < 0.09 THEN '6-8%'
         ELSE '9%+'
       END AS discount_band,
       COUNT(*)              AS order_lines,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct,
       ROUND(100.0 * AVG(profit < 0), 1)          AS pct_lines_losing_money
FROM orders
GROUP BY discount_band
ORDER BY MIN(discount);

-- name: profit_by_region
SELECT region,
       ROUND(SUM(sales), 0)  AS sales,
       ROUND(SUM(profit), 0) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY region
ORDER BY profit;

-- name: yearly_trend
SELECT SUBSTR(order_date, 1, 4) AS year,
       ROUND(SUM(sales), 0)     AS sales,
       ROUND(SUM(profit), 0)    AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY year
ORDER BY year;

-- name: profit_by_segment
SELECT customer_segment,
       ROUND(SUM(sales), 0)  AS sales,
       ROUND(SUM(profit), 0) AS profit,
       ROUND(100.0 * SUM(profit) / SUM(sales), 1) AS margin_pct
FROM orders
GROUP BY customer_segment
ORDER BY profit DESC;

-- name: loss_making_products_tables_bookcases
-- How widespread are the losses? Count products (not order lines) that lose money.
WITH p AS (
  SELECT sub_category, product_name, SUM(profit) AS profit
  FROM orders
  WHERE sub_category IN ('Tables', 'Bookcases')
  GROUP BY sub_category, product_name
)
SELECT sub_category,
       COUNT(*)                                   AS products,
       SUM(profit < 0)                            AS products_losing_money,
       ROUND(SUM(CASE WHEN profit < 0 THEN profit END), 0) AS total_loss_from_losers
FROM p
GROUP BY sub_category;
