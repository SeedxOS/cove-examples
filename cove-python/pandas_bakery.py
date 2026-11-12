# pandas: a table of three months of bakery orders (data/bakery_orders.csv). Reads the CSV,
# adds a column, sums up by month and by item, finds the best day, and writes an Excel-friendly
# CSV of the monthly totals. pandas comes with Cove Python.
from pathlib import Path

import pandas as pd

here = Path(__file__).parent
orders = pd.read_csv(here / "data" / "bakery_orders.csv", parse_dates=["date"])
orders["revenue"] = orders["quantity"] * orders["unit_price"]

print(f"{len(orders)} orders from {orders['date'].min():%d %B} to {orders['date'].max():%d %B %Y}")
print(orders.head(), "\n")

# Revenue by month and item: one row per item, one column per month.
orders["month"] = orders["date"].dt.strftime("%Y-%m")
table = orders.pivot_table(index="item", columns="month", values="revenue", aggfunc="sum", fill_value=0)
table["total"] = table.sum(axis=1)
table = table.sort_values("total", ascending=False)
print("Revenue by item and month:")
print(table.round(2), "\n")

# Weekends against weekdays: the average day.
daily = orders.groupby("date")["revenue"].sum().to_frame()
daily["weekend"] = daily.index.day_of_week >= 5
average = daily.groupby("weekend")["revenue"].mean()
print(f"An average weekday brings {average[False]:.2f}, an average weekend day {average[True]:.2f}")

best_day = daily["revenue"].idxmax()
print(f"Best day: {best_day:%A %d %B} with {daily.loc[best_day, 'revenue']:.2f}")
top = orders.groupby("item")["quantity"].sum().nlargest(3)
print("Most sold:", ", ".join(f"{item} ({count})" for item, count in top.items()))

output = here / "output" / "bakery_by_month.csv"
output.parent.mkdir(exist_ok=True)
table.round(2).to_csv(output)
print(f"\nSaved {output.relative_to(here)}")
