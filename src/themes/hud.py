COLORS = {
    0: "#141418",
    1: "#4a0404",
    2: "#880808",
    3: "#dc2626",
    4: "#ff2a2a",
}

CELL_SIZE = 11
CELL_GAP = 3
PADDING_X = 24
PADDING_Y = 28


def generate_hud_svg(data: dict) -> str:
    weeks = data["weeks"]
    num_weeks = len(weeks)

    width = PADDING_X * 2 + num_weeks * (CELL_SIZE + CELL_GAP)
    height = PADDING_Y * 2 + 7 * (CELL_SIZE + CELL_GAP) + 12

    cells_svg = []
    targets_svg = []

    for w_idx, week in enumerate(weeks):
        for day in week:
            d_idx = day["weekday"]
            level = day["level"]
            x = PADDING_X + w_idx * (CELL_SIZE + CELL_GAP)
            y = PADDING_Y + d_idx * (CELL_SIZE + CELL_GAP)
            color = COLORS.get(level, COLORS[0])

            cls = ' class="core-node"' if level == 4 else ""
            cells_svg.append(
                f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                f'rx="1" ry="1" fill="{color}"{cls} />'
            )

            # Target-Lock-Fadenkreuz für Level 4 Tage
            if level == 4:
                cx = x + CELL_SIZE / 2
                cy = y + CELL_SIZE / 2
                delay = round((w_idx * 0.12) % 5.0, 2)
                targets_svg.append(
                    f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="8" class="target-ring" '
                    f'style="animation-delay: {delay}s;" />'
                )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <linearGradient id="laserGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff0000" stop-opacity="0" />
      <stop offset="50%" stop-color="#ff2a2a" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff0000" stop-opacity="0" />
    </linearGradient>
  </defs>

  <style>
    .bg {{ fill: #0a0a0d; }}
    .hud-frame {{
      fill: none;
      stroke: #dc2626;
      stroke-width: 1.5;
      stroke-opacity: 0.6;
    }}
    .hud-text {{
      font-family: 'Courier New', monospace;
      font-size: 9px;
      fill: #ef4444;
      letter-spacing: 1.5px;
      opacity: 0.75;
    }}
    .core-node {{
      filter: drop-shadow(0 0 4px #ff2a2a);
    }}
    .target-ring {{
      fill: none;
      stroke: #ff4d4d;
      stroke-width: 1;
      stroke-dasharray: 4 3;
      opacity: 0;
      animation: targetLock 5s ease-in-out infinite;
    }}
    @keyframes targetLock {{
      0%, 70%, 100% {{ opacity: 0; transform-origin: center; }}
      80%, 90% {{ opacity: 0.85; }}
    }}
    .scanner {{
      animation: scanGrid 6s linear infinite;
    }}
    @keyframes scanGrid {{
      0%   {{ transform: translateX({PADDING_X - 10}px); }}
      100% {{ transform: translateX({width - PADDING_X + 10}px); }}
    }}
  </style>

  <!-- Hintergrund -->
  <rect width="100%" height="100%" rx="6" class="bg" />

  <!-- HUD-Ecken -->
  <path class="hud-frame" d="M 10 22 L 10 10 L 22 10" />
  <path class="hud-frame" d="M {width - 22} 10 L {width - 10} 10 L {width - 10} 22" />
  <path class="hud-frame" d="M 10 {height - 22} L 10 {height - 10} L 22 {height - 10}" />
  <path class="hud-frame" d="M {width - 22} {height - 10} L {width - 10} {height - 10} L {width - 10} {height - 22}" />

  <!-- Status-Text -->
  <text x="26" y="18" class="hud-text">SYS.SCAN // ACTIVE</text>
  <text x="{width - 135}" y="18" class="hud-text">NODES: {data["total"]}</text>

  <!-- Contribution-Grid -->
  <g id="grid">
    {"".join(cells_svg)}
  </g>

  <!-- Target-Locks -->
  <g id="targets">
    {"".join(targets_svg)}
  </g>

  <!-- Roter Laser-Scanner -->
  <g class="scanner">
    <rect x="-12" y="{PADDING_Y - 6}" width="24" height="{7 * (CELL_SIZE + CELL_GAP) + 12}" fill="url(#laserGrad)" />
    <line x1="0" y1="{PADDING_Y - 8}" x2="0" y2="{PADDING_Y + 7 * (CELL_SIZE + CELL_GAP) + 6}" stroke="#ff5555" stroke-width="1.5" />
  </g>
</svg>
"""
    return svg