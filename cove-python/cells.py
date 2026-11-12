# %% [markdown]
# # Cells in a Python file
# Lines starting with `# %%` split this file into cells, like a notebook in a plain .py file.
# Put the cursor in a cell and choose "Run Current Cell in Cove Python" from the ▶ menu or the
# Command Palette: the cell runs in an interactive window, and its variables stay for the next one.

# %%
import numpy as np

radius = np.linspace(0.5, 3, 6)
area = np.pi * radius**2
print("radius:", radius)
print("area:  ", area.round(2))

# %%
# Uses `radius` and `area` from the cell above.
import matplotlib.pyplot as plt

plt.plot(radius, area, marker="o")
plt.xlabel("radius")
plt.ylabel("area")
plt.title("A circle's area grows with the square of its radius")
plt.show()

# %%
ratio = area / radius**2
print("area / radius² is always", ratio.round(6)[0], "(that is pi)")
