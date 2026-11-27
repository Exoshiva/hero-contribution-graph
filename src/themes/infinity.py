# Farben inspiriert von den Infinity-Steinen (Level 1-4 + spezieller Gold-Akzent)
STONE_COLORS = {
    0: "#161b22",
    1: "#7c3aed",  # Power (Lila)
    2: "#2563eb",  # Space (Blau)
    3: "#dc2626",  # Reality (Rot)
    4: "#f59e0b",  # Soul / Mind (Gold-Orange)
}

CELL_SIZE = 11
CELL_GAP = 3
PADDING_X = 20
PADDING_Y = 24


def generate_infinity_svg(data: dict) -> str:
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

            # Bei Level 3/4 ab und zu den Time-Stone (Grün) einstreuen
            if level == 3 and (w_idx + d_idx) % 4 == 0:
                color = "#10b981"  # Time (Grün)
            else:
                color = STONE_COLORS.get(level, STONE_COLORS[0])

            # Jede zweite aktive Kachel wird vom "Snap" erfasst
            is_snapped = level > 0 and ((w_idx + d_idx) % 2 == 0)
            if is_snapped:
                delay = round((w_idx * 0.06), 2)
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                    f'rx="2" ry="2" fill="{color}" class="dust" style="animation-delay: {delay}s;" />'
                )
            else:
                glow = ' class="stone-glow"' if level == 4 else ""
                cells_svg.append(
                    f'<rect x="{x}" y="{y}" width="{CELL_SIZE}" height="{CELL_SIZE}" '
                    f'rx="2" ry="2" fill="{color}"{glow} />'
                )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <style>
    .bg {{ fill: #0d1117; }}
    .stone-glow {{
      filter: drop-shadow(0 0 4px #f59e0b);
    }}
    .dust {{
      animation: snapDust 9s ease-in-out infinite;
    }}
    @keyframes snapDust {{
      0%, 25% {{
        opacity: 1;
        transform: translate(0px, 0px) scale(1);
      }}
      45%, 65% {{
        opacity: 0;
        transform: translate(14px, -18px) scale(0.3);
      }}
      85%, 100% {{
        opacity: 1;
        transform: translate(0px, 0px) scale(1);
      }}
    }}
  </style>

  <!-- Hintergrund -->
  <rect width="100%" height="100%" rx="8" class="bg" />

  <!-- Contribution-Kacheln -->
  <g id="grid">
    {"".join(cells_svg)}
  </g>
</svg>
"""
    return svg