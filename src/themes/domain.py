COLORS = {
    0: "#11111b",
    1: "#1e1b4b",  # Cursed Shadow
    2: "#2563eb",  # Lapse: Blue
    3: "#9333ea",  # Cursed Energy (Violett)
    4: "#e879f9",  # Hollow Purple Core
}

CELL_SIZE = 11
CELL_GAP = 3
PADDING_X = 20
PADDING_Y = 24


def generate_domain_svg(data: dict) -> str:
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

            cls = ' class="cursed-aura"' if level == 4 else ""
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                f'rx="2" ry="2" fill="{color}"{cls} />'
            )

    mid_y = height / 2
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <radialGradient id="hollowPurple" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1" />
      <stop offset="35%" stop-color="#e879f9" stop-opacity="0.9" />
      <stop offset="70%" stop-color="#7e22ce" stop-opacity="0.55" />
      <stop offset="100%" stop-color="#3b0764" stop-opacity="0" />
    </radialGradient>
  </defs>

  <style>
    .bg {{ fill: #05050a; }}
    .cursed-aura {{
      filter: drop-shadow(0 0 4px #d946ef);
    }}
    .void-orb {{
      animation: launchPurple 7s ease-in-out infinite;
    }}
    @keyframes launchPurple {{
      0%   {{ transform: translate(-40px, {mid_y:.0f}px) scale(0.7); opacity: 0; }}
      15%  {{ opacity: 1; }}
      50%  {{ transform: translate({width * 0.5:.0f}px, {mid_y:.0f}px) scale(1.15); opacity: 1; }}
      85%  {{ opacity: 1; }}
      100% {{ transform: translate({width + 40}px, {mid_y:.0f}px) scale(0.8); opacity: 0; }}
    }}
  </style>

  <rect width="100%" height="100%" rx="8" class="bg" />

  <g id="grid">
    {"".join(cells_svg)}
  </g>

  <!-- Hollow Purple Sphäre -->
  <g class="void-orb">
    <circle cx="0" cy="0" r="34" fill="url(#hollowPurple)" />
    <circle cx="0" cy="0" r="14" fill="none" stroke="#f0abfc" stroke-width="1.2" stroke-dasharray="6 4" opacity="0.8" />
  </g>
</svg>
"""
    return svg