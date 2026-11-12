# NumPy: arrays and fast math on whole arrays at once. A dice experiment, a little linear
# algebra, and a walk through a temperature table. NumPy comes with Cove Python.
import numpy as np

rng = np.random.default_rng(seed=2026)   # a fixed seed: the same "random" numbers every run

# Roll two dice a million times, without a loop.
rolls = rng.integers(1, 7, size=(1_000_000, 2))
sums = rolls.sum(axis=1)
counts = np.bincount(sums, minlength=13)[2:]
print("Two dice, a million rolls. How often each sum came up:")
for total, count in zip(range(2, 13), counts):
    bar = "#" * round(count / 4_000)
    print(f"  {total:>2} {count / len(sums):6.2%} {bar}")
print(f"Most common sum: {np.argmax(counts) + 2} (seven, as expected)")

# Linear algebra: solve two equations with two unknowns.
#   3 apples + 2 pears = 7.40
#   1 apple  + 4 pears = 8.30
prices = np.linalg.solve(np.array([[3, 2], [1, 4]]), np.array([7.40, 8.30]))
print(f"\nAn apple costs {prices[0]:.2f}, a pear {prices[1]:.2f}")

# A table as a 2-D array: average monthly highs (°C) of three cities.
cities = ["London", "Tokyo", "Sydney"]
highs = np.array([
    [8, 9, 12, 15, 18, 22, 24, 23, 20, 16, 11, 9],
    [10, 11, 14, 19, 23, 26, 30, 31, 27, 22, 17, 12],
    [26, 26, 25, 23, 20, 18, 17, 19, 21, 23, 24, 25],
])
months = np.array("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())
print("\nCity       mean  warmest  coldest  range")
for city, row in zip(cities, highs):
    print(f"{city:<9} {row.mean():5.1f}  {months[row.argmax()]:>7}  {months[row.argmin()]:>7}  {np.ptp(row):5}")
warm = months[(highs > 20).all(axis=0)]
print("Months above 20 °C in all three cities:", ", ".join(warm) if warm.size else "none")
print("Celsius to Fahrenheit, the whole table at once:\n", (highs * 9 / 5 + 32).round().astype(int))
