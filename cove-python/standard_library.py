# The standard library: what Python can do with nothing installed. Counts words with
# collections, finds dates with re and datetime, keeps notes in an SQLite database, works out
# statistics, and saves the results as JSON next to this file.
import collections
import datetime
import json
import re
import sqlite3
import statistics
import textwrap
from pathlib import Path

here = Path(__file__).parent

diary = """
2026-12-01 Started learning Python on my iPad. Printed my first table.
2026-12-03 Read a CSV file with the csv module. Then I sorted it by date.
2026-12-08 Tried pandas. pandas made the same table in two lines.
2026-12-12 Drew my first chart with Matplotlib. The chart opened in a new tab.
2026-12-15 Wrote a notebook with a table and a chart, all offline on a train.
"""

# Words, most common first (collections.Counter).
words = re.findall(r"[a-z]+", diary.lower())
common = collections.Counter(word for word in words if len(word) > 3)
print("Most common words:", ", ".join(f"{word} ({count})" for word, count in common.most_common(5)))

# Dates (re + datetime): how many days the diary covers, and the gaps between entries.
days = [datetime.date.fromisoformat(text) for text in re.findall(r"\d{4}-\d{2}-\d{2}", diary)]
gaps = [(later - earlier).days for earlier, later in zip(days, days[1:])]
print(f"{len(days)} entries over {(days[-1] - days[0]).days} days, "
      f"on average every {statistics.mean(gaps):.1f} days (median {statistics.median(gaps)})")
print("Weekdays:", ", ".join(day.strftime("%a") for day in days))

# SQLite: a real database in memory (use a file name instead of ":memory:" to keep it).
database = sqlite3.connect(":memory:")
database.execute("create table notes (day text, words integer, text text)")
for line in diary.strip().splitlines():
    day, text = line.split(" ", 1)
    database.execute("insert into notes values (?, ?, ?)", (day, len(text.split()), text))
longest_day, longest_words = database.execute(
    "select day, words from notes order by words desc limit 1").fetchone()
total, = database.execute("select sum(words) from notes").fetchone()
print(f"The database has {total} words; the longest entry is from {longest_day} ({longest_words} words).")

# textwrap: the last entry, wrapped to 32 characters.
print("\nThe last entry, wrapped:")
print(textwrap.indent(textwrap.fill(diary.strip().splitlines()[-1], width=32), "  "))

# json + pathlib: save a summary next to this file.
summary = {"entries": len(days), "first": days[0].isoformat(), "last": days[-1].isoformat(),
           "common_words": dict(common.most_common(5))}
output = here / "output" / "diary_summary.json"
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(summary, indent=2))
print(f"\nSaved {output.relative_to(here)}")
