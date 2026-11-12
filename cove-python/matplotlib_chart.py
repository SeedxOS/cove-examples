# Matplotlib: two charts in one figure, the monthly highs of six cities as lines and their yearly
# rain as bars. plt.show() opens the figure in a new tab beside this file; it is also saved as a
# PNG in the output folder. Matplotlib comes with Cove Python.
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt

here = Path(__file__).parent
highs = defaultdict(list)
rain = defaultdict(int)
with open(here / "data" / "cities.csv", newline="") as file:
    for row in csv.DictReader(file):
        highs[row["city"]].append(int(row["high_c"]))
        rain[row["city"]] += int(row["rain_mm"])

months = "J F M A M J J A S O N D".split()
figure, (left, right) = plt.subplots(1, 2, figsize=(10, 4.2), width_ratios=(3, 2), layout="constrained")

for city, values in highs.items():
    left.plot(range(12), values, marker="o", markersize=3, label=city)
left.set_xticks(range(12), months)
left.set_ylabel("Average high (°C)")
left.set_title("Warmth through the year")
left.grid(alpha=0.3)
left.legend(fontsize=8, ncols=2)

cities = sorted(rain, key=rain.get)
right.barh(cities, [rain[city] for city in cities], color="tab:blue")
right.set_xlabel("Rain in a year (mm)")
right.set_title("Rain")
for y, city in enumerate(cities):
    right.text(rain[city] + 30, y, f"{rain[city]:,}", va="center", fontsize=8)
right.set_xlim(0, max(rain.values()) * 1.2)

output = here / "output" / "cities.png"
output.parent.mkdir(exist_ok=True)
figure.savefig(output, dpi=150)
print(f"Saved {output.relative_to(here)}")
plt.show()
