import json
import re
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# Your GitHub username
USERNAME = "Talasudeepk"

# GitHub's public contribution calendar
URL = f"https://github.com/users/{USERNAME}/contributions"

# Download the page
response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)

response.raise_for_status()

# Read the HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find contribution-day elements
elements = soup.select("[data-date][data-level]")

if not elements:
    raise RuntimeError(
        "No contribution data found. GitHub's page structure may have changed."
    )

days = []

for element in elements:

    date = element.get("data-date")
    level = int(element.get("data-level", 0))

    # Read the contribution count from the tooltip
    tooltip = element.find("tool-tip")

    tooltip_text = tooltip.get_text(" ", strip=True) if tooltip else ""

    match = re.search(r"([\d,]+)\s+contributions?", tooltip_text)

    count = int(match.group(1).replace(",", "")) if match else 0

    days.append({
        "date": date,
        "level": level,
        "count": count
    })

# Calculate total contributions
total = sum(day["count"] for day in days)

# Prepare output
output = {
    "username": USERNAME,
    "total_contributions": total,
    "days": days
}

# Create data folder if needed
Path("data").mkdir(exist_ok=True)

# Save JSON
with open("data/contributions.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

print(f"Successfully fetched {len(days)} days!")
print(f"Total contributions: {total}")
print("Saved to data/contributions.json")