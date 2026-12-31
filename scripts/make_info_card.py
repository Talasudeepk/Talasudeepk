
from pathlib import Path
from html import escape

# 1. Create output folder
OUTPUT_DIR = Path("assets")
OUTPUT_DIR.mkdir(exist_ok=True)

# 2. Terminal information
lines = [
    ("$ whoami", "#FFA657"),
    ("Deepak | AI/ML Engineer in progress", "#FFFFFF"),
    ("$ education", "#FFA657"),
    ("B.Tech CSE (AI & ML) | KL University", "#FFFFFF"),
    ("$ currently_learning", "#FFA657"),
    ("Transformers | Hugging Face | LangGraph", "#58A6FF"),
    ("$ goal", "#FFA657"),
    ("Building intelligent AI agents.", "#FFFFFF"),
]

# 3. SVG dimensions
WIDTH = 900
HEIGHT = 360
FONT_SIZE = 20
CHAR_WIDTH = 12

# 4. Start SVG document
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',

    """
    <rect width="100%" height="100%" rx="18" fill="#0D1117"/>
    <rect x="1" y="1" width="898" height="358"
          rx="18" fill="none" stroke="#30363D"/>

    <circle cx="28" cy="27" r="7" fill="#FF5F56"/>
    <circle cx="52" cy="27" r="7" fill="#FFBD2E"/>
    <circle cx="76" cy="27" r="7" fill="#27C93F"/>

    <text x="450" y="33" text-anchor="middle"
          fill="#8B949E" font-size="14"
          font-family="monospace">
        deepak@github: ~
    </text>

    <line x1="0" y1="50" x2="900" y2="50"
          stroke="#30363D"/>
    """
]

# 5. Add animated text lines
for i, (content, color) in enumerate(lines):

    y = 95 + i * 34
    clip_id = f"clip{i}"

    text_width = len(content) * CHAR_WIDTH

    delay = i * 0.65

    svg.append(f"""
    <defs>
      <clipPath id="{clip_id}">
        <rect x="35" y="{y - FONT_SIZE}"
              width="0" height="30">
          <animate attributeName="width"
                   from="0"
                   to="{text_width}"
                   dur="1.2s"
                   begin="{delay}s"
                   fill="freeze"/>
        </rect>
      </clipPath>
    </defs>

    <text x="35" y="{y}"
          font-family="monospace"
          font-size="{FONT_SIZE}"
          fill="{color}"
          clip-path="url(#{clip_id})">
      {escape(content)}
    </text>
    """)

# 6. Finish SVG
svg.append("</svg>")

# 7. Save file
output_file = OUTPUT_DIR / "terminal-card.svg"
output_file.write_text("\n".join(svg), encoding="utf-8")

print(f"Animated terminal card created: {output_file}")
