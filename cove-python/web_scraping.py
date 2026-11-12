# Web scraping with requests and Beautiful Soup: downloads the contents page of Python's
# standard library documentation and lists its chapters. Needs an internet connection.
# requests and beautifulsoup4 come with Cove Python.
import sys

import requests
from bs4 import BeautifulSoup

address = "https://docs.python.org/3/library/index.html"
try:
    response = requests.get(address, timeout=20, headers={"User-Agent": "Cove Python example"})
    response.raise_for_status()
except requests.RequestException as error:
    print(f"Could not load {address}: {error}")
    print("Check the internet connection and run the file again.")
    sys.exit(1)

page = BeautifulSoup(response.text, "html.parser")
print(page.title.get_text(strip=True))
print(f"{len(response.content) / 1024:.0f} KB, {len(page.find_all('a'))} links\n")

# The chapters are the first level of the table of contents (li.toctree-l1).
chapters = page.select("li.toctree-l1 > a")
for number, link in enumerate(chapters, start=1):
    title = link.get_text(" ", strip=True)
    sections = link.find_parent("li").select("li.toctree-l2")
    pages = f" ({len(sections)} page{'s' if len(sections) > 1 else ''})" if sections else ""
    print(f"{number:>2}. {title}{pages}")

if not chapters:
    print("The page's layout changed: no chapters found.")
    sys.exit(1)
