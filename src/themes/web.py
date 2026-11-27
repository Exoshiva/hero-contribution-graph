import math


# Farbpalette: Dunkles GitHub-Theme mit Crimson/Red-Abstufungen
COLORS = {
    0: "#161b22",
    1: "#450a0a",
    2: "#991b1b",
    3: "#dc2626",
    4: "#ef4444",
}

CELL_SIZE = 11
CELL_GAP = 3
PADDING_X = 20
PADDING_Y = 25


def generate_web_svg(data: dict) -> str:
    weeks = data["weeks"]
    num_weeks = len(weeks)

    width = PADDING_X * 2 + num_weeks * (CELL_SIZE + CELL_GAP)
    height = PADDING_Y * 2 + 7 * (CELL_SIZE + CELL_GAP) + 10

    cells_svg = []
    anchor_points = []

    for w_idx, week in enumerate(weeks):
        for day in week:
            d_idx = day["weekday"]
            level = day["level"]
            x = PADDING_X + w_idx * (CELL_SIZE + CELL_GAP)
            y = PADDING_Y + d_idx * (CELL_SIZE + CELL_GAP)
            color = COLORS.get(level, COLORS[0])

            # Aktive Tage (Level 3 & 4) als Ankerpunkte für Spinnennetze sammeln
            if level >= 3:
                anchor_points.append((x + CELL_SIZE / 2, y + CELL_SIZE / 2))

            glow_class = ' class="hot-cell"' if level == 4 else ""
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                f'rx="2" ry="2" fill="{color}"{glow_class} />'
            )

    # Spinnenfäden zwischen nahegelegenen Ankerpunkten generieren
    webs_svg = []
    if len(anchor_points) > 1:
        # Sortiert von links nach rechts verbinden
        anchor_points.sort(key=lambda p: p[0])
        for i in range(len(anchor_points) - 1):
            x1, y1 = anchor_points[i]
            x2, y2 = anchor_points[i + 1]
            dist = math.hypot(x2 - x1, y2 - y1)
            if dist < 140:  # Nur verbinden, wenn die Punkte nicht zu weit auseinander liegen
                delay = round((i * 0.15) % 4.0, 2)
                webs_svg.append(
                    f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                    f'class="web-line" style="animation-delay: {delay}s;" />'
                )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <style>
    .bg {{ fill: #0d1117; }}
    .hot-cell {{
      filter: drop-shadow(0 0 3px #ef4444);
    }}
    .web-line {{
      stroke: #e2e8f0;
      stroke-width: 1;
      stroke-opacity: 0.45;
      stroke-dasharray: 200;
      stroke-dashoffset: 200;
      animation: shootWeb 6s ease-in-out infinite;
    }}
    @keyframes shootWeb {{
      0%, 10% {{ stroke-dashoffset: 200; stroke-opacity: 0; }}
      30%, 75% {{ stroke-dashoffset: 0; stroke-opacity: 0.55; }}
      95%, 100% {{ stroke-dashoffset: 0; stroke-opacity: 0; }}
    }}
    .swinger {{
      animation: swingAcross 10s ease-in-out infinite;
    }}
    @keyframes swingAcross {{
      0%   {{ transform: translate({PADDING_X}px, 16px) rotate(-12deg); }}
      25%  {{ transform: translate({width * 0.3:.0f}px, {height * 0.55:.0f}px) rotate(10deg); }}
      50%  {{ transform: translate({width * 0.65:.0f}px, 22px) rotate(-10deg); }}
      75%  {{ transform: translate({width - PADDING_X - 20}px, {height * 0.5:.0f}px) rotate(12deg); }}
      100% {{ transform: translate({PADDING_X}px, 16px) rotate(-12deg); }}
    }}
  </style>

  <!-- Hintergrund -->
  <rect width="100%" height="100%" rx="8" class="bg" />

  <!-- Contribution-Kacheln -->
  <g id="grid">
    {"".join(cells_svg)}
  </g>

  <!-- Animierte Spinnenfäden -->
  <g id="webs">
    {"".join(webs_svg)}
  </g>

  <!-- Schwingender Web-Swinger (stilisierte Maske + Faden nach oben) -->
  <g class="swinger">
    <line x1="0" y1="-60" x2="0" y2="-8" stroke="#f8fafc" stroke-width="1.2" stroke-opacity="0.7" />
    <ellipse cx="0" cy="0" rx="8" ry="10" fill="#dc2626" stroke="#1e293b" stroke-width="1.2" />
    <!-- Augen -->
    <path d="M -5 -2 Q -2 -4 -1 1 Q -4 3 -5 -2 Z" fill="#ffffff" stroke="#0f172a" stroke-width="0.8" />
    <path d="M 5 -2 Q 2 -4 1 1 Q 4 3 5 -2 Z" fill="#ffffff" stroke="#0f172a" stroke-width="0.8" />
  </g>
</svg>
"""
    return svg