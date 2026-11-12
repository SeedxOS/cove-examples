# SciPy: science and engineering math. Fits a curve to measurements, finds where a ball lands,
# integrates, and asks whether two groups really differ. SciPy comes with Cove Python.
import numpy as np
from scipy import integrate, optimize, stats

# 1. Curve fitting: a cup of tea cooling down (temperature every 2 minutes).
minutes = np.arange(0, 22, 2)
tea = np.array([90.0, 80.6, 72.6, 65.4, 59.6, 54.4, 50.1, 46.2, 43.2, 40.3, 38.0])


def cooling(t, room, start, rate):
    """Newton's law of cooling: the tea approaches the room's temperature."""
    return room + (start - room) * np.exp(-rate * t)


(room, start, rate), _ = optimize.curve_fit(cooling, minutes, tea, p0=(20, 90, 0.1))
print(f"Tea: the room is about {room:.1f} °C; the tea loses {rate:.1%} of its extra warmth each minute")
drinkable = optimize.brentq(lambda t: cooling(t, room, start, rate) - 60, 0, 60)
print(f"It reaches 60 °C, nice to drink, after {drinkable:.1f} minutes")

# 2. Root finding: a ball thrown at 12 m/s, 50 degrees up, from 1.5 m. When does it land?
g, speed, angle = 9.81, 12.0, np.radians(50)
height = lambda t: 1.5 + speed * np.sin(angle) * t - g * t**2 / 2
landing = optimize.brentq(height, 0.1, 10)
print(f"Ball: lands after {landing:.2f} s, {speed * np.cos(angle) * landing:.1f} m away")

# 3. Integration: the area under a bell curve between -1 and 1 (about 68 %).
area, error = integrate.quad(stats.norm.pdf, -1, 1)
print(f"Bell curve: {area:.4f} of it lies within one standard deviation (error under {error:.0e})")

# 4. Statistics: did a new watering plan make the tomato plants taller? (cm after 6 weeks)
old = np.array([41.2, 38.5, 44.1, 39.8, 42.0, 40.3, 37.9, 43.5])
new = np.array([45.3, 44.8, 42.1, 47.6, 46.2, 43.9, 48.0, 44.4])
result = stats.ttest_ind(new, old)
print(f"Tomatoes: new plan {new.mean():.1f} cm against {old.mean():.1f} cm, p = {result.pvalue:.4f}",
      "-> a real difference" if result.pvalue < 0.05 else "-> could be chance")
