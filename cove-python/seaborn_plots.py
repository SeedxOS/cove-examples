# seaborn: good-looking statistical charts from a pandas table in a few lines. Shows the monthly
# highs of six cities as a heat map and the spread of rain per city as box plots.
# seaborn comes with Cove Python (its sample data sets need the internet, so this uses our own).
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

here = Path(__file__).parent
cities = pd.read_csv(here / "data" / "cities.csv")
order = list(dict.fromkeys(cities["month"]))  # Jan … Dec, as in the file

sns.set_theme(style="whitegrid", context="notebook")
figure, (heat, boxes) = plt.subplots(1, 2, figsize=(11, 4.4), width_ratios=(3, 2), layout="constrained")

table = cities.pivot(index="city", columns="month", values="high_c")[order]
sns.heatmap(table, annot=True, fmt="d", cmap="coolwarm", cbar_kws={"label": "°C"},
            annot_kws={"fontsize": 7}, ax=heat)
heat.set_title("Average high by month")
heat.set(xlabel="", ylabel="")
heat.tick_params(axis="y", rotation=0)

sns.boxplot(data=cities, x="rain_mm", y="city", hue="city", palette="Blues", legend=False, ax=boxes)
boxes.set_title("Rain in a month")
boxes.set(xlabel="mm", ylabel="")

wettest = cities.loc[cities["rain_mm"].idxmax()]
print(f"The wettest month in the table: {wettest['month']} in {wettest['city']}, {wettest['rain_mm']} mm")
output = here / "output" / "seaborn.png"
output.parent.mkdir(exist_ok=True)
figure.savefig(output, dpi=150)
print(f"Saved {output.relative_to(here)}")
plt.show()
