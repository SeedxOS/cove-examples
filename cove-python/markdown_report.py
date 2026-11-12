# A Markdown report: Python writes report.md with a heading, a table, a list and a chart, from
# the bakery orders. Open output/report.md and tap Open Preview (the icon with the magnifier at
# the top right) to see it formatted, the chart included.
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # this file only saves the chart, it does not open it in a tab
import matplotlib.pyplot as plt
import pandas as pd

here = Path(__file__).parent
output = here / "output"
output.mkdir(exist_ok=True)

orders = pd.read_csv(here / "data" / "bakery_orders.csv", parse_dates=["date"])
orders["revenue"] = orders["quantity"] * orders["unit_price"]
by_item = orders.groupby("item").agg(sold=("quantity", "sum"), revenue=("revenue", "sum"))
by_item = by_item.sort_values("revenue", ascending=False)
weekly = orders.set_index("date")["revenue"].resample("W").sum()

figure, axes = plt.subplots(figsize=(7, 2.6), layout="constrained")
axes.plot(weekly.index, weekly.values, marker="o", color="tab:orange")
axes.set_title("Revenue per week")
axes.grid(alpha=0.3)
figure.savefig(output / "weekly.png", dpi=120)

rows = "\n".join(f"| {item} | {row.sold} | {row.revenue:,.2f} |" for item, row in by_item.iterrows())
best_week = weekly.idxmax()
report = f"""# Bakery report

Orders from **{orders['date'].min():%d %B}** to **{orders['date'].max():%d %B %Y}**, made by
`markdown_report.py` with pandas and Matplotlib.

## Sales by item

| Item | Sold | Revenue |
| --- | ---: | ---: |
{rows}

## Highlights

- Total revenue: **{orders['revenue'].sum():,.2f}**
- Best week: the week ending {best_week:%d %B} ({weekly.max():,.2f})
- Best seller: {by_item['sold'].idxmax()}

![Revenue per week](weekly.png)
"""
(output / "report.md").write_text(report)
print(f"Wrote output/report.md and output/weekly.png ({len(by_item)} items, {len(weekly)} weeks).")
print("Open output/report.md and tap Open Preview to see it formatted.")
