
from pathlib import Path
from PIL import Image
from html import escape

ROOT = Path(__file__).resolve().parent.parent

INPUT = ROOT / "data/source-prepped.png"
OUTPUT = ROOT / "assets/ascii-portrait.svg"

# ASCII density ramp
RAMP = " .`:-=+*cs#%@"

# Load preprocessed image
image = Image.open(INPUT).convert("L")

# SVG configuration
COLS = 100
FONT_SIZE = 12
CHAR_WIDTH = 7.2
LINE_HEIGHT = 12
PADDING = 20

ROWS = max(1, round(
    image.height / image.width
    * COLS * CHAR_WIDTH / LINE_HEIGHT
))

image = image.resize(
    (COLS, ROWS),
    Image.Resampling.LANCZOS
)

# Convert pixels into ASCII characters
ascii_rows = []

for y in range(ROWS):
    line = ""

    for x in range(COLS):
        brightness = image.getpixel((x, y))

        index = round(
            (255 - brightness) / 255
            * (len(RAMP) - 1)
        )

        line += RAMP[index]

    ascii_rows.append(line)

# SVG dimensions
WIDTH = COLS * CHAR_WIDTH + PADDING * 2
HEIGHT = ROWS * LINE_HEIGHT + PADDING * 2

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',

    '<rect width="100%" height="100%" '
    'rx="14" fill="#0D1117"/>'
]

# Animate each ASCII row
for i, line in enumerate(ascii_rows):

    y = PADDING + (i + 1) * LINE_HEIGHT
    delay = i * 0.08
    row_width = COLS * CHAR_WIDTH

    svg.append(f"""
    <defs>
        <clipPath id="row{i}">
            <rect x="{PADDING}"
                  y="{y - FONT_SIZE}"
                  width="0"
                  height="{LINE_HEIGHT + 2}">
                <animate attributeName="width"
                         from="0"
                         to="{row_width}"
                         begin="{delay}s"
                         dur="0.8s"
                         fill="freeze"/>
            </rect>
        </clipPath>
    </defs>

    <text x="{PADDING}" y="{y}"
          font-family="monospace"
          font-size="{FONT_SIZE}"
          fill="#C9D1D9"
          xml:space="preserve"
          clip-path="url(#row{i})">{escape(line)}</text>
    """)

svg.append("</svg>")

OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text("\n".join(svg), encoding="utf-8")

print("Animated ASCII portrait generated!")
print(f"Saved: {OUTPUT}")
