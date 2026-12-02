# Tableau dashboard build guide

Goal: a one-page dashboard that answers the same question as the SQL analysis: **where does this retailer lose money?**

Data file: `retail_sales_tableau.csv` (8,399 order lines, cleaned: UTF-8, real dates, plus `order_year`, `profit_margin_pct` and `is_loss_making`).

Free tool: Tableau Public (public.tableau.com), which has a desktop app and a web editor.

## 1. Connect

1. Open Tableau Public, then **Connect to a file, then Text file**, and pick `retail_sales_tableau.csv`.
2. Check that `order_date` has a date type and `province` has a geographic role (State/Province). If the map does not plot, set the country to Canada, since the provinces in this dataset are Canadian.

## 2. Calculated fields

Create these (Analysis menu, then **Create Calculated Field**):

```
Profit Ratio
SUM([profit]) / SUM([sales])
```

```
Discount Band
IF [discount] < 0.03 THEN "0-2%"
ELSEIF [discount] < 0.06 THEN "3-5%"
ELSEIF [discount] < 0.09 THEN "6-8%"
ELSE "9%+" END
```

## 3. Sheets

| Sheet | How to build it | What it shows |
|---|---|---|
| 1. Profit by sub-category | Rows: `sub_category`. Columns: SUM(`profit`). Sort descending. Colour by SUM(`profit`), diverging, centre at 0. | Tables and Bookcases are negative |
| 2. Sales and profit by year | Columns: `order_year`. Rows: SUM(`sales`) and SUM(`profit`). Dual axis or two lines. | Sales flat to falling; 2012 margin lowest |
| 3. Profit by province | Double-click `province` to make a map. Colour by SUM(`profit`). | Where profit comes from |
| 4. Loss-making share by discount band | Rows: `Discount Band`. Columns: % of order lines where `is_loss_making` = Loss (drag `is_loss_making` to Colour, then Show as percentage of row). | Loss rate rises as discount rises |
| 5. KPI tiles | Three small sheets: SUM(`sales`), SUM(`profit`), `Profit Ratio`. | $14.9M, $1.52M, 10.2% |

Expected numbers to check against (from the SQL analysis): Tables -$99K profit, Bookcases -$34K, overall margin 10.2%, 50.8% of order lines lose money.

## 4. Dashboard

1. **Dashboard, then New Dashboard.** Size: Automatic or 1200 x 800.
2. Layout: KPI tiles across the top, Sheet 1 on the left, Sheet 2 top right, Sheet 4 bottom right. Add Sheet 3 if it fits.
3. Add filters: `order_year`, `category`. Apply to all worksheets (filter dropdown, then Apply to Worksheets, then All Using This Data Source).
4. Title: "Where does the retailer lose money?". Add a one-line takeaway text box: "Tables and Bookcases lose money; shipping and discounts do not explain it."
5. Remove default clutter: sheet titles you do not need, extra legends.

## 5. Publish

1. **File, then Save to Tableau Public**, and sign in to a free account.
2. Open the published link in a private browser window to check that it works without login.
3. Copy the link. It goes in:
   - the README of this repo (add a "Dashboard" line at the top),
   - your resume project line,
   - LinkedIn, in the Featured section.

## 6. Be ready to explain

- Why did you colour by profit with 0 as the centre?
- What does `Profit Ratio` mean, and why is it a ratio of sums and not an average of row-level ratios?
- What does this dashboard not tell you? (No product cost column, so it cannot show why Tables lose money.)
