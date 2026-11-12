# Cove Python examples

Cove Python is Python 3.14 inside Cove itself. It runs on this iPhone or iPad, without an internet
connection, and comes with NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly,
seaborn, SymPy, requests and Beautiful Soup. There is nothing to install.

## Run a file

Open a `.py` file and press ▶ in the editor's top-right corner: it runs in a terminal tab.
Or open a terminal in this folder and type `python3 hello.py`. The comment at the top of each file
says what it shows. Charts and pictures open in a new tab beside your code. Files the
examples make go into the `output` folder.

## Notebooks

Open `weather_notebook.ipynb` and tap **Run All**. If Cove asks for a kernel, pick
**Cove Python**. Each cell's result, a table or a chart, appears right under it. Change a cell and
run it again: the variables stay until you choose **Restart Cove Python**.

`cells.py` is a plain Python file split into cells with `# %%` lines. Put the cursor in a cell
and choose **Run Current Cell in Cove Python** from the ▶ menu.

| File | What it shows |
| --- | --- |
| `hello.py` | `print()` and `input()`: asks your name and a number, prints a times table |
| `standard_library.py` | Built-in modules: counting words, dates, an SQLite database, JSON files |
| `numpy_basics.py` | NumPy arrays: a million dice rolls, two equations, a table of temperatures |
| `pandas_bakery.py` | pandas: three months of bakery orders summed up by month, item and weekday |
| `matplotlib_chart.py` | Matplotlib: a line chart and a bar chart that open in a new tab |
| `scipy_science.py` | SciPy: fitting a curve, finding where a ball lands, a statistics test |
| `sklearn_flowers.py` | scikit-learn: a model learns to tell three kinds of flowers apart |
| `pillow_postcard.py` | Pillow: paints a sunset postcard and a sketch of it |
| `seaborn_plots.py` | seaborn: a heat map and box plots from a pandas table |
| `sympy_algebra.py` | SymPy: algebra, equations, derivatives and integrals with symbols |
| `web_scraping.py` | requests and Beautiful Soup: reads a web page and lists its chapters (needs the internet) |
| `markdown_report.py` | Writes a Markdown report with a table and a chart: open `output/report.md` and tap Open Preview |
| `cove_device.py` | `import cove`: your device's model, battery and network, a banner, a copy to the clipboard |
| `cells.py` | A Python file split into cells with `# %%` |
| `weather_notebook.ipynb` | A notebook: a colored table, a summary and a chart of six cities' weather |
| `plotly_notebook.ipynb` | A notebook with Plotly charts you can zoom and tap |

The data is in `data`: `cities.csv` (approximate monthly highs and rain of six cities) and
`bakery_orders.csv` (made-up orders of a small bakery).

## iOS features and games

These examples use Cove Python's Metal 2D `scene` engine (with Box2D physics), `audio`, `photos`, `coreml`, and `pygame-ce`. Full-screen scenes and games show an **×** button in the top-right corner to close them.

| File | What it shows |
| --- | --- |
| `scene_clock.py` | `scene`: a live analog and digital clock drawn with Metal |
| `physics_playground.py` | `scene` + Box2D: tap anywhere to drop bouncing balls and blocks onto slanted shelves |
| `gpu_particles.py` | `scene.ParticleEmitter`: GPU-accelerated particle fountain and tap-to-burst sparks |
| `audio_synth.py` | `audio`: synthesizes a C-major arpeggio, plays it and exports `output/chime.wav` |
| `photos_filter.py` | `photos` + Pillow: picks a photo, adds a warm tint and white frame, and saves it |
| `coreml_demo.py` | `coreml` + NumPy: inspects and runs a `.mlpackage` or `.mlmodel` on device |
| `pygame_bounce.py` | `pygame-ce`: bouncing orbs with synthesized sound effects — tap to add more |

## More packages

Type `pip install` and a package name in the terminal, or use **Install Python Package for Cove
Python…** in the Command Palette. Packages written only in Python install and work offline
afterwards. Packages that need to be compiled cannot run inside an iOS app; the terminal's Linux Python (`python3-linux`,
`pip-linux`) can install those.

For a project of its own, make an environment: `python3 -m venv .venv`, then
`. .venv/bin/activate`. Its `python3` and `pip` are Cove Python's, and its packages stay in the
project.

The `cove-sdk` folder next to this one has many more scripts that use your device: notifications,
dialogs, photos, the calendar, location, widgets and Shortcuts.
