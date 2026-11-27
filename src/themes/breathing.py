COLORS = {
    0: "#0f172a",
    1: "#0369a1",  # Water Breathing (Tiefblau)
    2: "#06b6d4",  # Water Breathing (Cyan)
    3: "#ea580c",  # Hinokami (Flamme)
    4: "#facc15",  # Sun Core (Gold-Gelb)
}

CELL_SIZE = 11
CELL_GAP = 3
PADDING_X = 20
PADDING_Y = 24


def generate_breathing_svg(data: dict) -> str:
    weeks = data["weeks"]
    num_weeks = len(weeks)

    width = PADDING_X * 2 + num_weeks * (CELL_SIZE + CELL_GAP)
    height = PADDING_Y * 2 + 7 * (CELL_SIZE + CELL_GAP) + 8

    cells_svg = []
    for w_idx, week in enumerate(weeks):
        for day in week:
            d_idx = day["weekday"]
            level = day["level"]
            x = PADDING_X + w_idx * (CELL_SIZE + CELL_GAP)
            y = PADDING_Y + d_idx * (CELL_SIZE + CELL_GAP)
            color = COLORS.get(level, COLORS[0])

            cls = ' class="flame-cell"' if level >= 3 else ""
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                f'rx="2" ry="2" fill="{color}"{cls} />'
            )

    mid_y = height / 2
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <linearGradient id="slashGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#06b6d4" />
      <stop offset="50%" stop-color="#f97316" />
      <stop offset="100%" stop-color="#fef08a" />
    </linearGradient>
  </defs>

  <style>
    .bg {{ fill: #090d16; }}
    .flame-cell {{
      filter: drop-shadow(0 0 3px #f97316);
    }}
    .katana-slash {{
      fill: none;
      stroke: url(#slashGrad);
      stroke-width: 3.5;
      stroke-linecap: round;
      filter: drop-shadow(0 0 6px #fb923c);
      stroke-dasharray: {width * 1.4:.0f};
      stroke-dashoffset: {width * 1.4:.0f};
      animation: breathingSlash 5s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    @keyframes breathingSlash {{
      0%, 15% {{ stroke-dashoffset: {width * 1.4:.0f}; opacity: 0; }}
      20% {{ opacity: 1; }}
      55% {{ stroke-dashoffset: 0; opacity: 1; }}
      75%, 100% {{ stroke-dashoffset: -{width * 1.4:.0f}; opacity: 0; }}
    }}
  </style>

  <rect width="100%" height="100%" rx="8" class="bg" />

  <g id="grid">
    {"".join(cells_svg)}
  </g>

  <!-- Geschwungener Breathing-Slash -->
  <path class="katana-slash"
        d="M -20 {mid_y + 25:.0f} Q {width * 0.25:.0f} {mid_y - 45:.0f}, {width * 0.5:.0f} {mid_y:.0f} T {width + 20} {mid_y - 20:.0f}" />
</svg>
"""
    return svg