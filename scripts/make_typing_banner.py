
from pathlib import Path
from html import escape

messages = [
    "Aspiring AI/ML Engineer",
    "Exploring Large Language Models",
    "Learning Agentic AI with LangGraph",
    "Building Intelligent AI Systems"
]

WIDTH = 850
HEIGHT = 100

# Animation timing
DURATION = 4
TOTAL_DURATION = len(messages) * DURATION

svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{WIDTH}" height="{HEIGHT}" '
    f'viewBox="0 0 {WIDTH} {HEIGHT}">',

    '<rect width="100%" height="100%" '
    'rx="14" fill="#0D1117"/>',

    '<text x="30" y="60" fill="#58A6FF" '
    'font-size="25" font-family="monospace">❯</text>'
]

for i, message in enumerate(messages):

    text_width = len(message) * 16

    start = i * DURATION / TOTAL_DURATION
    typed = (i * DURATION + 1.5) / TOTAL_DURATION
    hold = (i * DURATION + 3) / TOTAL_DURATION
    end = (i + 1) * DURATION / TOTAL_DURATION

    times = [0, start, typed, hold, end, 1]
    widths = [0, 0, text_width, text_width, 0, 0]

    # Remove duplicate timestamps
    frames = dict(zip(times, widths))

    key_times = ";".join(str(t) for t in frames)
    values = ";".join(str(v) for v in frames.values())

    svg.append(f"""
    <defs>
      <clipPath id="typing{i}">
        <rect x="65" y="25" width="0" height="55">

          <animate attributeName="width"
                   values="{values}"
                   keyTimes="{key_times}"
                   dur="{TOTAL_DURATION}s"
                   repeatCount="indefinite"/>

        </rect>
      </clipPath>
    </defs>

    <text x="65" y="60"
          font-family="monospace"
          font-size="25"
          fill="#FFFFFF"
          clip-path="url(#typing{i})">
      {escape(message)}
    </text>
    """)

svg.append("</svg>")

Path("assets").mkdir(exist_ok=True)

Path("assets/typing-banner.svg").write_text(
    "\n".join(svg),
    encoding="utf-8"
)

print("Typing banner fixed successfully!")
