
import json
from pathlib import Path
from datetime import date, timedelta

# 1. Read contribution data
with open("data/contributions.json", "r", encoding="utf-8") as file:
    data = json.load(file)

days = data["days"]

# 2. Convert dates into a dictionary
contributions = {
    date.fromisoformat(day["date"]): day["level"]
    for day in days
}

# 3. Find the calendar's date range
all_dates = sorted(contributions)

start_date = all_dates[0]

# Move backwards to Sunday
start_date -= timedelta(days=(start_date.weekday() + 1) % 7)

end_date = all_dates[-1]

# 4. SVG settings
CELL = 12
GAP = 4
STEP = CELL + GAP

LEFT = 45
TOP = 35

weeks = ((end_date - start_date).days // 7) + 1

WIDTH = LEFT + weeks * STEP + 15
HEIGHT = TOP + 7 * STEP + 30

# 5. GitHub-style colors
colors = [
    "#161B22",  # No contributions
    "#0E4429",
    "#006D32",
    "#26A641",
    "#39D353"
]

# 6. Start SVG
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',

    f'<rect width="100%" height="100%" rx="12" fill="#0D1117"/>',

    '<text x="15" y="22" fill="#C9D1D9" '
    'font-size="13" font-family="Arial">'
    f'{data["total_contributions"]} contributions'
    '</text>'
]

# 7. Add weekday labels
for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
    y = TOP + row * STEP + 10

    svg.append(
        f'<text x="5" y="{y}" fill="#8B949E" '
        f'font-size="9" font-family="Arial">{label}</text>'
    )

# 8. Draw contribution squares
current = start_date

while current <= end_date:

    week = (current - start_date).days // 7
    weekday = (current.weekday() + 1) % 7

    level = contributions.get(current, 0)
    level = max(0, min(level, 4))

    x = LEFT + week * STEP
    y = TOP + weekday * STEP

    delay = week * 0.04

    svg.append(f"""
    <rect x="{x}" y="{y}"
          width="{CELL}" height="{CELL}"
          rx="2"
          fill="{colors[level]}">
      <animate attributeName="opacity"
               from="0" to="1"
               begin="{delay}s"
               dur="0.4s"
               fill="freeze"/>
      <title>{current}: Level {level}</title>
    </rect>
    """)

    current += timedelta(days=1)

# 9. Finish SVG
svg.append("</svg>")

# 10. Save the heatmap
Path("assets").mkdir(exist_ok=True)

Path("assets/contribution-heatmap.svg").write_text(
    "\n".join(svg),
    encoding="utf-8"
)

print("Contribution heatmap generated successfully!")
print("Saved: assets/contribution-heatmap.svg")
